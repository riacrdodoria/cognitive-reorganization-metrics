# Startup Transcript Filtering Log

This workspace documents the review performed on the startup meeting transcripts provided in the upload package. The goal of this pass was to remove unusable startup transcripts from the analytical sample before downstream semantic and contextual analysis.

| Item | Value |
|---|---:|
| Total startup transcript files reviewed | 36 |
| Files kept in the filtered startup sample | 34 |
| Files excluded from the filtered startup sample | 2 |
| Scope of this filtering pass | Startup meeting transcripts only |

## Step 1 — Intake and extraction

In this step, all uploaded materials were copied into a structured working directory and both archive files were extracted for inspection. The startup transcript text files were staged separately from the Gorman-related archive files so that the startup sample could be screened without modifying the reference datasets.

| Output | Path |
|---|---|
| Working directory | `/home/ubuntu/transcript_review/` |
| Uploaded startup text files | `/home/ubuntu/transcript_review/input_txt/` |
| Extracted surgical team files | `/home/ubuntu/transcript_review/raw/surgical_team/` |
| Extracted submarine crew files | `/home/ubuntu/transcript_review/raw/subcrews/` |

## Step 2 — Startup transcript screening

In this step, each startup transcript was screened for structural integrity and content usability. The review combined file-level heuristics and direct inspection, with particular attention to transcripts that appeared mistranscribed, semantically incoherent, severely incomplete, or otherwise unsuitable for valid qualitative or computational analysis.

The quality screen checked whether files preserved the expected timestamped dialogue structure, whether the language matched the underlying meetings, and whether the resulting content remained interpretable enough for semantic analysis. This step was designed to remove transcripts that would contaminate the sample rather than contribute valid evidence.

| Screening artifact | Path |
|---|---|
| Startup quality table | `/home/ubuntu/transcript_review/analysis/startup_transcript_quality.csv` |
| Startup quality summary | `/home/ubuntu/transcript_review/analysis/startup_transcript_quality_summary.json` |
| Exclusion list | `/home/ubuntu/transcript_review/analysis/startup_exclusions.csv` |

## Step 3 — Exclusion decisions

Two startup files were removed from the analytical sample. The first exclusion was a meeting whose transcript had been substantially mistranscribed in English despite the underlying meeting being in Portuguese, producing text that was not semantically reliable. The second exclusion was a file that contained only a short fragment rather than a full usable meeting, which made it inappropriate to keep in the sample as a complete observational unit.

| File | Startup | Date | Decision | Reason |
|---|---|---|---|---|
| `2025.03.02PulsoE-life.txt` | E-life | 2025.03.02 | Excluded | Transcript is largely mistranscribed in English and unusable for semantic analysis. |
| `2025.03.10xPulsoUltraCharge.txt` | UltraCharge | 2025.03.10x | Excluded | File is only a short fragment and does not represent a complete usable meeting. |

## Step 4 — Build the filtered sample

In this step, all retained startup transcripts were copied into a clean sample folder and all excluded startup transcripts were copied into a separate exclusion folder. A manifest was also generated so that every original file has an explicit status and target location.

| Output | Path |
|---|---|
| Filtered startup sample | `/home/ubuntu/transcript_review/filtered_sample/startup/` |
| Excluded startup transcripts | `/home/ubuntu/transcript_review/excluded/startup/` |
| Full manifest | `/home/ubuntu/transcript_review/analysis/startup_sample_manifest.csv` |

## Step 5 — Operational note for downstream analysis

All downstream startup analyses should use the files in the filtered sample directory rather than the unreviewed input directory. The two excluded meetings should remain permanently out of the startup analytical sample unless a corrected replacement transcript is provided and re-reviewed.
