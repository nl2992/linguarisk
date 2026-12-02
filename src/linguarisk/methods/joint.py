"""Joint (simultaneous) conformal calibration across L language variants of one semantic item.
Nonconformity s[i,l] = 1 - p_l(true option). Language l set = {y : 1 - p_y <= q_l}.
Simultaneous event for item i: s[i,l] <= q_l for ALL l.
Exact result (B4/B6/M2): for fixed positive scales w (independent of the calibration items),
q_l = c*w_l with c = ceil((n+1)(1-a))-th order stat of max_l s[i,l]/w_l gives P(all covered) >= 1-a
under exchangeability of semantic items (items, not translations, are the exchangeable unit)."""
import numpy as np

def _kth(v, alpha):
    n = len(v); k = int(np.ceil((n + 1) * (1 - alpha)))
    return np.inf if k > n else np.sort(v)[k - 1]

def pooled(s, alpha):                       # B1: one threshold over all (item, language) scores
    return np.full(s.shape[1], _kth(s.ravel(), alpha))

def per_language(s, alpha):                 # B2: marginal per language
    return np.array([_kth(s[:, l], alpha) for l in range(s.shape[1])])

def bonferroni(s, alpha):                   # B3
    return per_language(s, alpha / s.shape[1])

def max_score(s, alpha, w=None):            # B4 (w=None) / generic scaled joint
    w = np.ones(s.shape[1]) if w is None else np.asarray(w, float)
    return _kth((s / w).max(1), alpha) * w

def dev_normalised(s_dev, s_cal, alpha):    # B6: w_l = dev-set 90th pct of language-l scores
    return max_score(s_cal, alpha, np.quantile(s_dev, 0.9, axis=0) + 1e-9)

def optimise_scales(s_dev, alpha, iters=3, grid=np.linspace(0.3, 3.0, 28)):
    """M2: coordinate search on DEV only for scales w minimising dev total set size at joint level alpha.
    Set size is measured on dev option-probabilities via callable `size_fn(q)`; set externally (see make_size_fn)."""
    raise NotImplementedError  # replaced by optimise_scales_sizefn

def optimise_scales_sizefn(s_dev, size_fn, alpha, iters=3, grid=np.linspace(0.3, 3.0, 28)):
    L = s_dev.shape[1]; w = np.ones(L)
    obj = lambda w_: size_fn(max_score(s_dev, alpha, w_))
    for _ in range(iters):
        for l in range(L):
            best = (obj(w), w[l])
            for g in grid:
                w2 = w.copy(); w2[l] = g; best = min(best, (obj(w2), g))
            w[l] = best[1]
    return w / w.mean()

def simultaneous_cov(s, q): return (s <= q).all(1).mean()
def lang_cov(s, q): return (s <= q).mean(0)


def sco(s, alpha, gamma=None, eps=1e-6):
    """B8: scaling-score outer rectangle (Rousseau and Messoudi 2026, Alg. 1), adapted to bounded scores.
    Returns per-language thresholds q_k = lambda * U_k. Infinite lambda -> q = 1 (full set)."""
    n, L = s.shape
    gamma = 1 - alpha if gamma is None else gamma
    m = int(np.clip(np.ceil(gamma * (n + 1)), 2, n))
    srt = np.sort(s, axis=0)
    Lk = np.maximum(srt[m - 2], eps)      # (m'-1)-th order statistic (1-indexed)
    Uk = srt[m - 1]                       # m'-th
    sig = (s / Lk).max(1)
    k = int(np.ceil((1 - alpha) * (n + 1)))
    lam = np.inf if k > n else np.sort(sig)[k - 1]
    return np.full(L, 1.0) if not np.isfinite(lam) else np.minimum(lam * Uk, 1.0)


def cleaveland_weights(s_dev, alpha, restarts=5, seed=0):
    """Cleaveland-style: weights a on the simplex minimising the empirical (1-alpha)-quantile of max_l a_l s_l.
    Returns scales w = 1/a (mean-normalised) for use with max_score."""
    from scipy.optimize import minimize
    n, L = s_dev.shape
    k = int(np.ceil((n + 1) * (1 - alpha)))
    k = min(k, n)

    def obj(theta):
        a = np.exp(theta - theta.max()); a /= a.sum()
        return np.sort((s_dev * a).max(1))[k - 1]

    rng = np.random.default_rng(seed)
    best = None
    for r in range(restarts):
        th0 = np.zeros(L) if r == 0 else rng.normal(scale=0.5, size=L)
        res = minimize(obj, th0, method="Nelder-Mead", options={"maxiter": 400 * L, "xatol": 1e-4, "fatol": 1e-8})
        if best is None or res.fun < best.fun:
            best = res
    a = np.exp(best.x - best.x.max()); a /= a.sum()
    w = 1.0 / np.maximum(a, 1e-9)
    return w / w.mean()
