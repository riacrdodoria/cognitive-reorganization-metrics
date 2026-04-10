from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.metrics import cohen_kappa_score

ROOT = Path(__file__).resolve().parents[2]

INPUT_DIR = ROOT / 'data' / 'processed' / 'lsh'
OUTPUT_DIR = ROOT / 'data' / 'processed' / 'metrics'
SUMMARY_DIR = ROOT / 'analysis' / '02_metrics' / 'outputs'
ENTROPY_WINDOW = 61
PCT_DET_WINDOW = 301
RMSE_WINDOW = 30
PREDICTION_HORIZON = 20
NOISE_RADIUS_PCT_DET = 0.03


def shannon_entropy(values: pd.Series) -> float:
    probabilities = values.value_counts(normalize=True)
    if probabilities.empty:
        return np.nan
    return float(-(probabilities * np.log2(probabilities)).sum())


def centered_window(series: pd.Series, center: int, radius: int) -> pd.Series:
    start = max(0, center - radius)
    stop = min(len(series), center + radius + 1)
    return series.iloc[start:stop]


def placeholder_pct_det(window_series: pd.Series) -> float:
    transitions = (window_series != window_series.shift(1)).sum()
    if len(window_series) <= 1:
        return np.nan
    return float(100 * (1 - (transitions / len(window_series))))


def placeholder_rmse(window_series: pd.Series) -> float:
    encoded = pd.factorize(window_series)[0].astype(float)
    if len(encoded) < 3:
        return np.nan
    diffs = np.diff(encoded)
    return float(np.sqrt(np.mean(diffs ** 2)))


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True) if 'OUTPUT_DIR' in globals() else None
    SUMMARY_DIR.mkdir(parents=True, exist_ok=True) if 'SUMMARY_DIR' in globals() else None
    print(f'Initialized step workspace: {Path(__file__).parent.name}')


if __name__ == '__main__':
    main()
