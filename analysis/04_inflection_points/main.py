from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.metrics import cohen_kappa_score

ROOT = Path(__file__).resolve().parents[2]

INPUT_DIR = ROOT / 'data' / 'processed' / 'metrics'
OUTPUT_FILE = ROOT / 'data' / 'processed' / 'inflection_points' / 'inflection_points.csv'
SUMMARY_DIR = ROOT / 'analysis' / '04_inflection_points' / 'outputs'
ALPHA_LEVELS = [0.05, 0.01]
MIN_SEPARATION_SECONDS = 60


def rmse_ucl(values: pd.Series, alpha: float) -> float:
    clean = values.dropna()
    if len(clean) < 2:
        return np.nan
    mean = clean.mean()
    sd = clean.std(ddof=1)
    t_critical = stats.t.ppf(1 - alpha, df=len(clean) - 1)
    return float(mean + t_critical * sd)


def merge_flagged_seconds(seconds: list[int]) -> list[tuple[int, int]]:
    if not seconds:
        return []
    ranges = []
    start = prev = seconds[0]
    for second in seconds[1:]:
        if second == prev + 1:
            prev = second
            continue
        ranges.append((start, prev))
        start = prev = second
    ranges.append((start, prev))
    return ranges


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True) if 'OUTPUT_DIR' in globals() else None
    SUMMARY_DIR.mkdir(parents=True, exist_ok=True) if 'SUMMARY_DIR' in globals() else None
    print(f'Initialized step workspace: {Path(__file__).parent.name}')


if __name__ == '__main__':
    main()
