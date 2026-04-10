from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.metrics import cohen_kappa_score

ROOT = Path(__file__).resolve().parents[2]

EVENT_FILE = ROOT / 'data' / 'processed' / 'events' / 'all_events.csv'
INFLECTION_FILE = ROOT / 'data' / 'processed' / 'inflection_points' / 'inflection_points.csv'
OUTPUT_DIR = ROOT / 'analysis' / '09_trigger_taxonomy' / 'outputs'
MIN_CATEGORY_COUNT = 1


def rank_categories(series: pd.Series) -> pd.DataFrame:
    counts = series.value_counts(dropna=False).rename_axis('category').reset_index(name='count')
    counts['rank'] = range(1, len(counts) + 1)
    return counts[['rank', 'category', 'count']]


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True) if 'OUTPUT_DIR' in globals() else None
    SUMMARY_DIR.mkdir(parents=True, exist_ok=True) if 'SUMMARY_DIR' in globals() else None
    print(f'Initialized step workspace: {Path(__file__).parent.name}')


if __name__ == '__main__':
    main()
