from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.metrics import cohen_kappa_score

ROOT = Path(__file__).resolve().parents[2]

STARTUP_METRICS_DIR = ROOT / 'data' / 'processed' / 'metrics'
GORMAN_INPUT_DIR = ROOT / 'data' / 'raw' / 'gorman'
OUTPUT_DIR = ROOT / 'analysis' / '03_convergent_validity' / 'outputs'
SURGICAL_LABEL = 'surgical'
SUBMARINE_LABEL = 'submarine'
CORRELATION_METHOD = 'pearson'


def load_context_files(input_dir: Path) -> pd.DataFrame:
    records = []
    for csv_path in sorted(input_dir.glob('*.csv')):
        records.append({'file_name': csv_path.name, 'path': csv_path, 'context': infer_context(csv_path.name)})
    return pd.DataFrame(records)


def infer_context(file_name: str) -> str:
    lower = file_name.lower()
    if lower.startswith('j'):
        return SURGICAL_LABEL
    if lower.startswith('e') or lower.startswith('t'):
        return SUBMARINE_LABEL
    return 'unknown'


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True) if 'OUTPUT_DIR' in globals() else None
    SUMMARY_DIR.mkdir(parents=True, exist_ok=True) if 'SUMMARY_DIR' in globals() else None
    print(f'Initialized step workspace: {Path(__file__).parent.name}')


if __name__ == '__main__':
    main()
