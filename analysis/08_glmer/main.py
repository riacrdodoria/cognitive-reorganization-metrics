from __future__ import annotations

from pathlib import Path
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.metrics import cohen_kappa_score

ROOT = Path(__file__).resolve().parents[2]

MODEL_INPUT_FILE = ROOT / 'analysis' / '08_glmer' / 'outputs' / 'model_input.csv'
OUTPUT_DIR = ROOT / 'analysis' / '08_glmer' / 'outputs'
DEFAULT_LINK_FUNCTION = 'logit'
RANDOM_EFFECT_GROUP = 'meeting_id'


def build_model_input_template() -> pd.DataFrame:
    return pd.DataFrame(columns=['meeting_id', 'event_id', 'outcome', 'predictor_1', 'predictor_2'])


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True) if 'OUTPUT_DIR' in globals() else None
    SUMMARY_DIR.mkdir(parents=True, exist_ok=True) if 'SUMMARY_DIR' in globals() else None
    print(f'Initialized step workspace: {Path(__file__).parent.name}')


if __name__ == '__main__':
    main()
