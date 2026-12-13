#!/usr/bin/env python3
"""03_models.py — thin wrapper that runs a known-answer model on simulated data."""

import numpy as np
from scipy import stats

from research.numbers import write_numbers


def main() -> None:
    # Simulated data with known answer for the pattern.
    rng = np.random.default_rng(42)
    x = rng.normal(0, 1, 100)
    y = 2 * x + rng.normal(0, 0.1, 100)
    slope, intercept, r, _p, _se = stats.linregress(x, y)
    numbers = {
        "slope": float(slope),
        "intercept": float(intercept),
        "r_squared": float(r**2),
        "n": 100,
    }
    write_numbers(numbers)
    print("models: wrote results/numbers.json")


if __name__ == "__main__":
    main()
