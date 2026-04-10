# Step 2 — Dynamic Communication Metrics

Input: LSH time series in `data/processed/lsh/` with columns `[second, speaker_id]`.

Output: One CSV per meeting in `data/processed/metrics/` with columns `[second, entropy, pct_det, rmse]`, plus descriptive summaries.

Key methodological decisions: Metrics are computed with centered sliding windows advanced in 1-second steps, using fixed window definitions for entropy, percent determinism, and RMSE.
