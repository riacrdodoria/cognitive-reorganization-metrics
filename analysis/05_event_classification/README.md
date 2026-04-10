# Step 5 — LLM Event Classification

Input: Raw startup transcripts together with inflection points from `data/processed/inflection_points/inflection_points.csv`.

Output: A single consolidated file `data/processed/events/all_events.csv` with one row per event across all meetings.

Key methodological decisions: The classifier should label semantically coherent speech events across the entire meeting corpus, not only windows around inflection points, while preserving the exact prompt version in `prompts/event_classification_v1.md`.
