# Startup Raw Data

This folder is reserved for the startup meeting transcript files that will be added by the researcher. Each meeting must be stored as one CSV file with the schema `[onset_seconds, speaker_id, text]` and no simultaneous speakers.

| Requirement | Specification |
|---|---|
| File format | One CSV per meeting |
| Required columns | `onset_seconds`, `speaker_id`, `text` |
| Time base | Seconds from meeting start |
| Silence coding | Not required |

Only reviewed startup meetings should be placed into this folder for the main analysis workflow. Two meetings are currently designated as permanent exclusions unless corrected replacements are obtained: `2025.03.02PulsoE-life` and `2025.03.10xPulsoUltraCharge`.
