from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.metrics import cohen_kappa_score

ROOT = Path(__file__).resolve().parents[2]

HUMAN_CODING_DIR = ROOT / 'data' / 'human_coding'
EVENT_FILE = ROOT / 'data' / 'processed' / 'events' / 'all_events.csv'
OUTPUT_DIR = ROOT / 'analysis' / '06_interrater_kappa' / 'outputs'
KAPPA_WEIGHTS = None


def cohen_kappa_from_columns(df: pd.DataFrame, coder_a: str, coder_b: str) -> float:
    clean = df[[coder_a, coder_b]].dropna()
    if clean.empty:
        return np.nan
    return float(cohen_kappa_score(clean[coder_a], clean[coder_b], weights=KAPPA_WEIGHTS))


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True) if 'OUTPUT_DIR' in globals() else None
    SUMMARY_DIR.mkdir(parents=True, exist_ok=True) if 'SUMMARY_DIR' in globals() else None
    print(f'Initialized step workspace: {Path(__file__).parent.name}')


if __name__ == '__main__':
    main()
