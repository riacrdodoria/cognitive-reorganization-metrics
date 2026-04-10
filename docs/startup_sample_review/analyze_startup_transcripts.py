from __future__ import annotations

import csv
import json
import os
import re
from collections import Counter
from pathlib import Path

BASE = Path('/home/ubuntu/transcript_review/input_txt')
OUT = Path('/home/ubuntu/transcript_review/analysis')
OUT.mkdir(parents=True, exist_ok=True)

PORTUGUESE_MARKERS = {
    'que','não','para','com','uma','mais','como','isso','gente','está','vou','porque','pra','também','tem','aqui','mas','ele','ela','você','vocês','foi','ser','deixa','então','quando','hoje','muito','negócio','cliente','mercado','produto','bateria','carregador','parceria','teste','projeto','time','startup','loja','brasil'
}
ENGLISH_MARKERS = {
    'the','and','is','are','this','that','with','for','not','you','your','today','will','what','when','where','good','thank','please','meeting','problem','solution','business','team','market','customer','product'
}
SPANISH_MARKERS = {
    'hola','gracias','pero','porque','para','usted','ustedes','hablar','donde','cuando'
}
TIMESTAMP_RE = re.compile(r'^\s*(\d{2}:\d{2})')
SPEAKER_RE = re.compile(r'^\s*\d{2}:\d{2}\s+([^:]+):\s*(.*)$')
WORD_RE = re.compile(r"[A-Za-zÀ-ÿ']+")


def tokenize(text: str):
    return [w.lower() for w in WORD_RE.findall(text)]


def analyze_file(path: Path):
    text = path.read_text(encoding='utf-8', errors='ignore')
    lines = [line for line in text.splitlines() if line.strip()]
    timestamp_lines = 0
    speaker_lines = 0
    speakers = Counter()
    words = []
    weird_short_english_lines = 0
    high_gibberish_lines = 0
    for line in lines:
        if TIMESTAMP_RE.match(line):
            timestamp_lines += 1
        m = SPEAKER_RE.match(line)
        content = line
        if m:
            speaker_lines += 1
            speakers[m.group(1).strip()] += 1
            content = m.group(2).strip()
        toks = tokenize(content)
        words.extend(toks)
        if toks:
            pt_hits = sum(t in PORTUGUESE_MARKERS for t in toks)
            en_hits = sum(t in ENGLISH_MARKERS for t in toks)
            long_non_pt = sum(len(t) >= 5 and t not in PORTUGUESE_MARKERS for t in toks)
            vowel_poor = sum(sum(ch in 'aeiouáéíóúâêôãõà' for ch in t.lower()) <= 1 and len(t) >= 5 for t in toks)
            if en_hits >= 2 and pt_hits == 0 and len(toks) <= 12:
                weird_short_english_lines += 1
            if len(toks) >= 8 and vowel_poor / len(toks) > 0.35:
                high_gibberish_lines += 1
            elif len(toks) >= 8 and en_hits >= 2 and pt_hits <= 1 and long_non_pt / len(toks) > 0.5:
                high_gibberish_lines += 1
    total_words = len(words)
    pt_count = sum(w in PORTUGUESE_MARKERS for w in words)
    en_count = sum(w in ENGLISH_MARKERS for w in words)
    es_count = sum(w in SPANISH_MARKERS for w in words)
    unique_words = len(set(words))
    repetition_ratio = 1 - (unique_words / total_words) if total_words else 0.0
    timestamp_ratio = timestamp_lines / len(lines) if lines else 0.0
    gibberish_ratio = high_gibberish_lines / len(lines) if lines else 0.0
    weird_english_ratio = weird_short_english_lines / len(lines) if lines else 0.0

    flags = []
    if timestamp_ratio < 0.6:
        flags.append('low_timestamp_structure')
    if en_count > pt_count * 1.5 and en_count >= 25:
        flags.append('english_dominant')
    if gibberish_ratio > 0.15:
        flags.append('high_gibberish_ratio')
    if weird_english_ratio > 0.10:
        flags.append('many_short_english_lines')
    if total_words < 150:
        flags.append('very_short')

    likely_bad = any(f in flags for f in ['english_dominant','high_gibberish_ratio','many_short_english_lines'])
    return {
        'file_name': path.name,
        'line_count': len(lines),
        'timestamp_lines': timestamp_lines,
        'timestamp_ratio': round(timestamp_ratio, 4),
        'speaker_lines': speaker_lines,
        'speaker_count': len(speakers),
        'top_speakers': '; '.join(f'{k} ({v})' for k, v in speakers.most_common(5)),
        'word_count': total_words,
        'pt_marker_count': pt_count,
        'en_marker_count': en_count,
        'es_marker_count': es_count,
        'repetition_ratio': round(repetition_ratio, 4),
        'gibberish_ratio': round(gibberish_ratio, 4),
        'weird_english_ratio': round(weird_english_ratio, 4),
        'flags': ';'.join(flags),
        'likely_bad': likely_bad,
    }


def main():
    rows = [analyze_file(path) for path in sorted(BASE.glob('*.txt')) if path.name != 'pasted_content.txt']
    with (OUT / 'startup_transcript_quality.csv').open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    summary = {
        'total_files': len(rows),
        'likely_bad_files': [r['file_name'] for r in rows if r['likely_bad']],
        'flag_counts': Counter(flag for r in rows for flag in r['flags'].split(';') if flag),
    }
    (OUT / 'startup_transcript_quality_summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')

if __name__ == '__main__':
    main()
