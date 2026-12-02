import numpy as np
from linguarisk.methods import joint as J
from linguarisk.data.synthetic import generate, scores

def test_max_score_joint_validity_with_fixed_scales():
    alpha, n, hits = 0.1, 150, []
    w = np.array([1, .5, 2, 1.0])
    for r in range(400):
        p, y = generate(n + 1000, [1.5, 1, .5, 0], 0.5, seed=r); s = scores(p, y)
        q = J.max_score(s[:n], alpha, w); hits.append(J.simultaneous_cov(s[n:], q))
    assert np.mean(hits) >= 1 - alpha - 0.02

def test_marginal_does_not_imply_joint():
    p, y = generate(20000, [1.5, 1, .5, 0, 1, 1, 1, 1], 0.0, seed=1); s = scores(p, y)
    q = J.per_language(s[:10000], 0.1)
    assert J.lang_cov(s[10000:], q).min() > 0.88 and J.simultaneous_cov(s[10000:], q) < 0.7

def test_bonferroni_conservative_under_dependence():
    p, y = generate(20000, [1.5] * 8, 0.9, seed=2); s = scores(p, y)
    assert J.simultaneous_cov(s[10000:], J.bonferroni(s[:10000], 0.1)) > 0.92
