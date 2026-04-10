from __future__ import annotations

import csv
import shutil
from pathlib import Path

SRC = Path('/home/ubuntu/transcript_review/input_txt')
BASE = Path('/home/ubuntu/transcript_review')
OUT = BASE / 'filtered_sample' / 'startup'
EXCLUDED = BASE / 'excluded' / 'startup'
MANIFEST = BASE / 'analysis' / 'startup_sample_manifest.csv'
EXCLUSIONS = BASE / 'analysis' / 'startup_exclusions.csv'

exclude_reasons = {
    '2025.03.02PulsoE-life.txt': 'Excluded from the sample because the transcript is largely mistranscribed in English despite being a Portuguese meeting, which makes the content unusable for semantic analysis.',
    '2025.03.10xPulsoUltraCharge.txt': 'Excluded from the sample because the file is only a short fragment of a meeting and does not represent a complete usable session for analysis.',
}

OUT.mkdir(parents=True, exist_ok=True)
EXCLUDED.mkdir(parents=True, exist_ok=True)
MANIFEST.parent.mkdir(parents=True, exist_ok=True)

rows = []
ex_rows = []
for path in sorted(SRC.glob('*.txt')):
    if path.name == 'pasted_content.txt':
        continue
    if path.name in exclude_reasons:
        target = EXCLUDED / path.name
        shutil.copy2(path, target)
        status = 'excluded'
        reason = exclude_reasons[path.name]
        ex_rows.append({'file_name': path.name, 'status': status, 'reason': reason})
    else:
        target = OUT / path.name
        shutil.copy2(path, target)
        status = 'kept'
        reason = ''
    rows.append({'file_name': path.name, 'status': status, 'target_path': str(target), 'reason': reason})

with MANIFEST.open('w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['file_name', 'status', 'target_path', 'reason'])
    writer.writeheader()
    writer.writerows(rows)

with EXCLUSIONS.open('w', newline='', encoding='utf-8') as f:
    writer = csv.DictWriter(f, fieldnames=['file_name', 'status', 'reason'])
    writer.writeheader()
    writer.writerows(ex_rows)
