"""End-to-end supervised learning pipeline runner."""

from __future__ import annotations

import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import argparse

from src.evaluate import generate_evaluation_reports
from src.train import run_training


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run end-to-end Flash-Flood Risk (Hill Terrain) supervised ML pipeline."
    )
    parser.add_argument("--regenerate", action="store_true", help="Regenerate synthetic dataset.")
    parser.add_argument("--samples", type=int, default=3600, help="Dataset row count if regenerating.")
    args = parser.parse_args()

    print("[1/2] Training supervised classifiers & runoff regressor...")
    summary = run_training(regenerate_data=args.regenerate, n_samples=args.samples)

    best_cls = summary["best_classifier_metrics"]
    reg_m = summary["regression_metrics"]
    print(
        f"Selected Classifier: {best_cls['selected_classifier']} | "
        f"Test Accuracy: {best_cls['test_accuracy']:.4f} | "
        f"Test Macro-F1: {best_cls['test_f1_macro']:.4f} | "
        f"ROC-AUC (OvR): {best_cls['test_roc_auc_ovr']:.4f}"
    )
    print(
        f"Selected Regressor:  {reg_m['selected_regressor']} | "
        f"Test R2: {reg_m['test_r2']:.4f} | "
        f"Test RMSE: {reg_m['test_rmse_m3s']:.2f} m3/s"
    )

    print("[2/2] Generating evaluation plots in reports/figures/...")
    figures = generate_evaluation_reports()
    for fig_path in figures:
        print(f"  - {fig_path}")


if __name__ == "__main__":
    main()
