from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.metrics import cohen_kappa_score

ROOT = Path(__file__).resolve().parents[2]

STARTUP_DIR = ROOT / 'data' / 'processed'
GORMAN_DIR = ROOT / 'data' / 'raw' / 'gorman'
OUTPUT_DIR = ROOT / 'analysis' / '11_cross_context' / 'outputs'
CONTEXT_COLUMN = 'context'
TEAM_COLUMN = 'team_id'


def initialize_comparison_table() -> pd.DataFrame:
    return pd.DataFrame(columns=[CONTEXT_COLUMN, TEAM_COLUMN, 'metric_name', 'metric_value'])


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True) if 'OUTPUT_DIR' in globals() else None
    SUMMARY_DIR.mkdir(parents=True, exist_ok=True) if 'SUMMARY_DIR' in globals() else None
    print(f'Initialized step workspace: {Path(__file__).parent.name}')


if __name__ == '__main__':
    main()
