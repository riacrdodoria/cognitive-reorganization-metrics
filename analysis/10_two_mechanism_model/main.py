from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.metrics import cohen_kappa_score

ROOT = Path(__file__).resolve().parents[2]

EVENT_FILE = ROOT / 'data' / 'processed' / 'events' / 'all_events.csv'
TRIGGER_FILE = ROOT / 'analysis' / '09_trigger_taxonomy' / 'outputs' / 'trigger_taxonomy.csv'
OUTPUT_DIR = ROOT / 'analysis' / '10_two_mechanism_model' / 'outputs'
DISRUPTION_LABEL = 'disrupts'
PROPOSAL_LABEL = 'proposes'


def split_mechanisms(df: pd.DataFrame) -> dict[str, pd.DataFrame]:
    return {
        DISRUPTION_LABEL: df[df['smm_impact'] == DISRUPTION_LABEL].copy(),
        PROPOSAL_LABEL: df[df['smm_impact'] == PROPOSAL_LABEL].copy(),
    }


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True) if 'OUTPUT_DIR' in globals() else None
    SUMMARY_DIR.mkdir(parents=True, exist_ok=True) if 'SUMMARY_DIR' in globals() else None
    print(f'Initialized step workspace: {Path(__file__).parent.name}')


if __name__ == '__main__':
    main()
