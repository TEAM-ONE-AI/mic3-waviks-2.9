"""Evaluation harness for Challenge 2.9 (Waviks TEM laser heating)."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

import numpy as np

from mic3.cli import run_full_pipeline


def mean_ci95(values: list[float]) -> tuple[float, float]:
    arr = np.asarray(values, dtype=float)
    mean = float(np.mean(arr))
    if len(arr) < 2:
        return mean, 0.0
    se = float(np.std(arr, ddof=1) / math.sqrt(len(arr)))
    return mean, 1.96 * se


def run_smoke_eval(seed: int = 42, n_tasks: int = 12) -> dict:
    """Backward-compatible deterministic smoke benchmark."""
    rng = np.random.default_rng(seed)
    baseline_err = rng.normal(loc=10.0, scale=1.5, size=n_tasks).tolist()
    candidate_err = rng.normal(loc=4.2, scale=1.0, size=n_tasks).tolist()
    b_mean, b_ci = mean_ci95(baseline_err)
    c_mean, c_ci = mean_ci95(candidate_err)
    return {
        "status": "smoke_placeholder",
        "seed": seed,
        "n_acquisitions": n_tasks,
        "observable": "placeholder_error",
        "unit": "nm",
        "baseline": {"mean": round(b_mean, 4), "ci95": round(b_ci, 4)},
        "candidate": {"mean": round(c_mean, 4), "ci95": round(c_ci, 4)},
        "paired_delta_mean": round(c_mean - b_mean, 4),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Challenge 2.9 full evaluation suite.")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--n-samples", type=int, default=80)
    parser.add_argument("--output", type=Path, default=Path("results/eval_summary.json"))
    parser.add_argument("--log-mlflow", action="store_true")
    args = parser.parse_args()

    summary = run_full_pipeline(
        output_dir=args.output.parent,
        n_samples=args.n_samples,
        seed=args.seed,
        log_mlflow=args.log_mlflow,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary["cases"], indent=2))


if __name__ == "__main__":
    main()
