"""Known-answer test on simulated data — the pattern for new model code."""

import numpy as np
from scipy import stats


def test_linregress_known_answer():
    rng = np.random.default_rng(42)
    x = rng.normal(0, 1, 100)
    y = 2 * x + rng.normal(0, 0.1, 100)
    slope, intercept, r, _p, _se = stats.linregress(x, y)
    assert abs(slope - 2.0) < 0.05
    assert abs(intercept) < 0.05
    assert r**2 > 0.99
