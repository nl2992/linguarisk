import numpy as np
from linguarisk.methods import joint as J
from linguarisk.data.synthetic import generate, scores


def _cov(method, reps=300, n=200, L=4, rho=0.5, alpha=0.1):
    hits = []
    for r in range(reps):
        p, y = generate(n + 1000, [1.5, 1.0, 0.5, 0.2][:L], rho, seed=r)
        s = scores(p, y)
        q = method(s[:n], alpha)
        hits.append(J.simultaneous_cov(s[n:], q))
    return float(np.mean(hits))


def test_sco_joint_validity():
    assert _cov(J.sco) >= 0.9 - 0.02


def test_cleaveland_scales_valid_and_normalised():
    def m(s, a):
        w = J.cleaveland_weights(s[: len(s) // 2], a, restarts=2)
        assert abs(w.mean() - 1) < 1e-9 and (w > 0).all()
        return J.max_score(s[len(s) // 2:], a, w)
    assert _cov(m, reps=150, n=400) >= 0.9 - 0.025
