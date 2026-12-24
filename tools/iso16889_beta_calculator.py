#!/usr/bin/env python3
"""ISO 16889 Beta-Ratio & Filtration Efficiency Calculator (MIT License)."""
import argparse


def beta_to_efficiency(beta: float) -> dict:
    if beta < 1.0:
        raise ValueError("Beta ratio must be >= 1.0")
    eff = (1.0 - 1.0 / beta) * 100.0
    passed_per_million = round(1_000_000 / beta, 1)
    return {
        "beta_ratio": beta,
        "capture_efficiency_pct": round(eff, 4),
        "particles_passing_per_1m_upstream": passed_per_million,
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description="Convert ISO 16889 Beta ratio Bx(c) to capture efficiency %.")
    p.add_argument("--beta", type=float, default=200.0, help="ISO 16889 Beta ratio (e.g., 75, 200, 1000)")
    a = p.parse_args()
    for k, v in beta_to_efficiency(a.beta).items():
        print(f"{k}: {v}")
