"""Synthetic aligned multilingual option probabilities (SMOKE ONLY, not evidence about real models).
Shared latent item difficulty d_i induces cross-language error dependence (rho controls strength);
language l has its own skill a_l (resource level). K options, softmax probabilities."""
import numpy as np

def generate(n, skills, rho=0.6, K=4, seed=0, noise_sd=None):
    rng = np.random.default_rng(seed); L = len(skills)
    d = rng.normal(size=(n, 1)); e = rng.normal(size=(n, L, K))
    y = rng.integers(0, K, n)
    z = np.sqrt(1 - rho) * e
    if noise_sd is not None:
        z = z * np.asarray(noise_sd)[None, :, None]
    gap = np.asarray(skills)[None, :] - 1.5 * np.sqrt(rho) * d      # true-option logit boost
    z[np.arange(n), :, y] += gap
    z = 1.5 * z; p = np.exp(z - z.max(-1, keepdims=True)); p /= p.sum(-1, keepdims=True)
    return p, y

def scores(p, y):                           # (n, L) nonconformity of true option
    return 1 - p[np.arange(len(y)), :, y]

def mean_total_size(p, q):                  # p (n,L,K), q (L,) -> mean over items of sum_l |C_l|
    return (((1 - p) <= q[None, :, None]).sum(-1)).sum(1).mean()
