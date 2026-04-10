# Step 4 — Inflection Point Identification

Input: Metric time series in `data/processed/metrics/` with columns `[second, entropy, pct_det, rmse]`.

Output: A consolidated file `data/processed/inflection_points/inflection_points.csv` and descriptive summaries written locally.

Key methodological decisions: Inflection points are defined from one-tailed RMSE confidence limits, merged across contiguous flagged seconds, and separated by at least 60 seconds.
