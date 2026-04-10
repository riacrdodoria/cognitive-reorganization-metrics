# Step 1 — LSH (Last-Speaker-Holds)

Input: Raw startup transcript CSV files in `data/raw/startup/` with columns `[onset_seconds, speaker_id, text]`.

Output: One CSV per meeting in `data/processed/lsh/` with columns `[second, speaker_id]`, plus summary tables written locally in this folder.

Key methodological decisions: The series uses a 1 Hz clock, starts at second 0, ends at the final second of the last turn, and assigns each second to the most recent turn onset at or before that second.
