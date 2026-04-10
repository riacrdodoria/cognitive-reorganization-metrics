from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.metrics import cohen_kappa_score

ROOT = Path(__file__).resolve().parents[2]

TRANSCRIPT_DIR = ROOT / 'data' / 'raw' / 'startup'
INFLECTION_FILE = ROOT / 'data' / 'processed' / 'inflection_points' / 'inflection_points.csv'
PROMPT_FILE = ROOT / 'prompts' / 'event_classification_v1.md'
OUTPUT_FILE = ROOT / 'data' / 'processed' / 'events' / 'all_events.csv'
EVENT_WINDOW_SECONDS = 180


EVENT_COLUMNS = [
    'meeting_id', 'event_id', 'event_category', 'smm_impact', 'smm_dimension',
    'smm_perturbation', 'onset_seconds', 'duration_seconds', 'temporal_position',
    'hit_inflection'
]


def initialize_event_table() -> pd.DataFrame:
    return pd.DataFrame(columns=EVENT_COLUMNS)


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True) if 'OUTPUT_DIR' in globals() else None
    SUMMARY_DIR.mkdir(parents=True, exist_ok=True) if 'SUMMARY_DIR' in globals() else None
    print(f'Initialized step workspace: {Path(__file__).parent.name}')


if __name__ == '__main__':
    main()
