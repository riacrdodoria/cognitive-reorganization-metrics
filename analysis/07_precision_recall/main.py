from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.metrics import cohen_kappa_score

ROOT = Path(__file__).resolve().parents[2]

REFERENCE_DIR = ROOT / 'data' / 'human_coding'
PREDICTION_FILE = ROOT / 'data' / 'processed' / 'events' / 'all_events.csv'
OUTPUT_DIR = ROOT / 'analysis' / '07_precision_recall' / 'outputs'
OVERLAP_THRESHOLD = 0.5


def safe_divide(numerator: float, denominator: float) -> float:
    return float(numerator / denominator) if denominator else np.nan


def precision_recall(tp: int, fp: int, fn: int) -> dict[str, float]:
    precision = safe_divide(tp, tp + fp)
    recall = safe_divide(tp, tp + fn)
    return {'precision': precision, 'recall': recall}


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True) if 'OUTPUT_DIR' in globals() else None
    SUMMARY_DIR.mkdir(parents=True, exist_ok=True) if 'SUMMARY_DIR' in globals() else None
    print(f'Initialized step workspace: {Path(__file__).parent.name}')


if __name__ == '__main__':
    main()
