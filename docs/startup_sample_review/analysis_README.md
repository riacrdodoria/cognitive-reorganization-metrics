# Analysis Artifacts README

This folder contains the screening outputs generated during the startup transcript filtering pass. It records the evidence used to support inclusion and exclusion decisions before building the final startup sample.

## Step 1 — Build transcript quality diagnostics

The file `startup_transcript_quality.csv` contains one row per startup meeting transcript with structural and language-oriented diagnostics. These fields were used only for screening support and were interpreted together with direct file inspection when a transcript looked suspicious.

| File | Purpose |
|---|---|
| `startup_transcript_quality.csv` | File-by-file diagnostics for the startup transcript set |
| `startup_transcript_quality_summary.json` | Compact summary of flagged transcript issues |

## Step 2 — Record exclusion decisions

The file `startup_exclusions.csv` records the startup transcripts that were removed from the sample and the reason for each removal. This file is the authoritative exclusion record for this screening pass.

## Step 3 — Record final manifest

The file `startup_sample_manifest.csv` records the status of every startup transcript file as either kept or excluded, together with its destination path in the reviewed workspace. Downstream processing should rely on this manifest or the filtered sample directory rather than the raw upload folder.
