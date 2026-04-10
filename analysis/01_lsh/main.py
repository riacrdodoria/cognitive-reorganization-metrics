from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.metrics import cohen_kappa_score

ROOT = Path(__file__).resolve().parents[2]

INPUT_DIR = ROOT / 'data' / 'raw' / 'startup'
OUTPUT_DIR = ROOT / 'data' / 'processed' / 'lsh'
SUMMARY_DIR = ROOT / 'analysis' / '01_lsh' / 'outputs'
TIME_COLUMN = 'onset_seconds'
SPEAKER_COLUMN = 'speaker_id'
TEXT_COLUMN = 'text'
TARGET_HZ = 1
START_SECOND = 0


def build_lsh_series(df: pd.DataFrame) -> pd.DataFrame:
    df = df.sort_values(TIME_COLUMN).reset_index(drop=True)
    if df.empty:
        return pd.DataFrame(columns=['second', 'speaker_id'])

    onset_seconds = df[TIME_COLUMN].astype(float).round().astype(int).tolist()
    speakers = df[SPEAKER_COLUMN].astype(str).tolist()
    final_second = max(onset_seconds)
    rows = []
    current_index = 0
    current_speaker = speakers[0]
    for second in range(START_SECOND, final_second + 1):
        while current_index + 1 < len(onset_seconds) and onset_seconds[current_index + 1] <= second:
            current_index += 1
            current_speaker = speakers[current_index]
        rows.append({'second': second, 'speaker_id': current_speaker})
    return pd.DataFrame(rows)


def summarize_floor_time(lsh_df: pd.DataFrame) -> pd.DataFrame:
    if lsh_df.empty:
        return pd.DataFrame(columns=['speaker_id', 'seconds', 'floor_time_pct'])
    counts = lsh_df['speaker_id'].value_counts().sort_index()
    total = counts.sum()
    return pd.DataFrame({
        'speaker_id': counts.index,
        'seconds': counts.values,
        'floor_time_pct': (counts.values / total) * 100,
    })


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True) if 'OUTPUT_DIR' in globals() else None
    SUMMARY_DIR.mkdir(parents=True, exist_ok=True) if 'SUMMARY_DIR' in globals() else None
    print(f'Initialized step workspace: {Path(__file__).parent.name}')


if __name__ == '__main__':
    main()
