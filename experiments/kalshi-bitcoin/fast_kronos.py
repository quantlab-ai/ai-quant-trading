"""Draw many Kronos price paths quickly.

Kronos's own predictor re-reads the whole price history for every step of every path. All our paths share
one history, so this reads it once and reuses it. Run `python fast_kronos.py` to check that the result matches
Kronos's own code."""
import sys
import numpy as np, torch, torch.nn.functional as F
sys.path.insert(0, "vendor/Kronos")
from model import Kronos, KronosTokenizer
from model.kronos import calc_time_stamps, sample_from_logits

def rope(x, rot, pos):
    """Rotary positions, same formula as Kronos's RotaryPositionalEmbedding, starting at position pos."""
    t = torch.arange(pos, pos + x.shape[-2], device=x.device).type_as(rot.inv_freq)
    f = torch.einsum("i,j->ij", t, rot.inv_freq); e = torch.cat((f, f), -1)
    a, b = x.chunk(2, -1)
    return x * e.cos() + torch.cat((-b, a), -1) * e.sin()

def heads(x, m): return x.view(x.shape[0], x.shape[1], m.n_heads, m.head_dim).transpose(1, 2)

def attend(q, shared, own):
    """Attention over a history shared by all paths, plus each path's own new steps."""
    (k0, v0), d = shared, q.shape[-1] ** 0.5
    s0 = torch.einsum("bhqd,hkd->bhqk", q, k0[0])
    s = s0 if own is None else torch.cat((s0, q @ own[0].transpose(-1, -2)), -1)
    w = (s / d).softmax(-1); n = k0.shape[2]
    out = torch.einsum("bhqk,hkd->bhqd", w[..., :n], v0[0])
    if own is not None: out = out + w[..., n:] @ own[1]
    return out.transpose(1, 2).reshape(q.shape[0], q.shape[2], -1)

class Paths:
    def __init__(self, model, s1, s2, stamp, n):
        """Read the shared history once. s1, s2: [1, T] tokens; stamp: [1, T, 5]; n: number of paths."""
        self.m, self.n, self.t = model, n, s1.shape[1]
        self.hist, self.own = [], [None] * len(model.transformer)
        x = model.embedding([s1, s2]) + model.time_emb(stamp)
        for b in model.transformer:
            a, h = b.self_attn, b.norm1(x)
            k, v = rope(heads(a.k_proj(h), a), a.rotary, 0), heads(a.v_proj(h), a)
            self.hist.append((k, v))
            o = F.scaled_dot_product_attention(rope(heads(a.q_proj(h), a), a.rotary, 0), k, v, is_causal=True)
            x = x + a.out_proj(o.transpose(1, 2).reshape(x.shape)); x = x + b.ffn(b.norm2(x))
        x = model.norm(x)
        c = model.dep_layer.cross_attn
        self.c_hist = (heads(c.k_proj(x), c), heads(c.v_proj(x), c)); self.c_own = None
        self.last = x[:, -1:].expand(n, -1, -1)

    def s1_logits(self): return self.m.head(self.last)[:, -1]

    def s2_logits(self, s1):
        # Kronos applies position 0 to the single query and to every key here, which is the same as no rotation
        d = self.m.dep_layer; c = d.cross_attn
        o = c.out_proj(attend(heads(c.q_proj(self.m.embedding.emb_s1(s1)), c), self.c_hist, self.c_own))
        return self.m.head.cond_forward(d.norm(self.last + o))[:, -1]

    def step(self, s1, s2, stamp):
        """Add one new step to every path."""
        add = lambda old, new: new if old is None else tuple(torch.cat(z, 2) for z in zip(old, new))
        x = self.m.embedding([s1, s2]) + self.m.time_emb(stamp.expand(self.n, 1, 5))
        for i, b in enumerate(self.m.transformer):
            a, h = b.self_attn, b.norm1(x)
            self.own[i] = add(self.own[i], (rope(heads(a.k_proj(h), a), a.rotary, self.t), heads(a.v_proj(h), a)))
            x = x + a.out_proj(attend(rope(heads(a.q_proj(h), a), a.rotary, self.t), self.hist[i], self.own[i]))
            x = x + b.ffn(b.norm2(x))
        x = self.m.norm(x); c = self.m.dep_layer.cross_attn
        self.c_own = add(self.c_own, (heads(c.k_proj(x), c), heads(c.v_proj(x), c)))
        self.last, self.t = x, self.t + 1

@torch.no_grad()
def final_prices(model, tok, df, x_time, y_time, n, top_p=0.9, T=1.0):
    """Closing price at the last step of n separate paths. Same scaling and sampling as KronosPredictor."""
    dev = next(model.parameters()).device
    x = df[["open", "high", "low", "close", "volume"]].copy(); x["amount"] = x.volume * x[["open", "high", "low", "close"]].mean(axis=1)
    x = x.to_numpy(np.float32); mean, std = x.mean(0), x.std(0)
    z = torch.tensor(np.clip((x - mean) / (std + 1e-5), -5, 5), device=dev)[None]
    st = lambda s: torch.tensor(calc_time_stamps(s).to_numpy(np.float32), device=dev)[None]
    xs, ys = st(x_time), st(y_time)
    s1, s2 = tok.encode(z, half=True)
    p = Paths(model, s1, s2, xs, n); g1, g2 = [], []
    for i in range(len(y_time)):
        a = sample_from_logits(p.s1_logits(), T, 0, top_p); b = sample_from_logits(p.s2_logits(a), T, 0, top_p)
        g1.append(a); g2.append(b)
        if i < len(y_time) - 1: p.step(a, b, ys[:, i:i + 1])
    g1, g2 = torch.cat(g1, 1), torch.cat(g2, 1); out = []
    for j in range(0, n, 20):
        c = g1[j:j + 20].shape[0]
        d = tok.decode([torch.cat((s1.expand(c, -1), g1[j:j + 20]), 1), torch.cat((s2.expand(c, -1), g2[j:j + 20]), 1)], half=True)
        out.append(d[:, -1, 3].cpu().numpy())
    return np.concatenate(out) * (std[3] + 1e-5) + mean[3]

def load(dev="cpu"):
    return Kronos.from_pretrained("NeoQuasar/Kronos-base").eval().to(dev), KronosTokenizer.from_pretrained("NeoQuasar/Kronos-Tokenizer-base").eval().to(dev)

if __name__ == "__main__":
    m, _ = load(); torch.manual_seed(1)
    r = lambda hi, *s: torch.randint(0, hi, s)
    T, n, S = 400, 2, 5
    s1, s2 = r(2 ** m.s1_bits, 1, T), r(2 ** m.s2_bits, 1, T); a, b = r(2 ** m.s1_bits, n, S), r(2 ** m.s2_bits, n, S)
    stamp = torch.stack([r(h, 1, T + S) for h in (60, 24, 7, 28, 12)], -1).float()
    worst = 0
    with torch.no_grad():
        p = Paths(m, s1, s2, stamp[:, :T], n)
        for i in range(S):
            f1, f2 = torch.cat((s1.expand(n, -1), a[:, :i]), 1), torch.cat((s2.expand(n, -1), b[:, :i]), 1)
            l1, ctx = m.decode_s1(f1, f2, stamp[:, :T + i].expand(n, -1, -1)); l2 = m.decode_s2(ctx, a[:, i:i + 1])
            e1, e2 = (l1[:, -1] - p.s1_logits()).abs().max(), (l2[:, -1] - p.s2_logits(a[:, i:i + 1])).abs().max()
            worst = max(worst, float(e1), float(e2)); p.step(a[:, i:i + 1], b[:, i:i + 1], stamp[:, T + i:T + i + 1])
    print("largest difference from Kronos's own code:", worst, "on outputs of size", round(float(l1.abs().max()), 1))
