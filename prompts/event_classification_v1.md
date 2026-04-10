# Event Classification Prompt v1

This file defines the target schema for the LLM-based event classification step. The exact production prompt should preserve these labels and decision rules so outputs remain comparable across iterations.

## Event definition

An event is a semantically coherent speech segment in a startup meeting. It may correspond to a single turn or to a short exchange, provided that the unit remains topically coherent.

## Required output fields

| Field | Allowed values | Decision rule |
|---|---|---|
| `event_category` | `idea_proposal`, `problem_identification`, `status_update`, `clarification_request`, `decision_request`, `new_information`, `disagreement`, `challenge_or_question`, `emotional_expression`, `external_reference`, `topic_shift`, `reflection`, `other` | Assign the single best category for the event. |
| `smm_impact` | `disrupts`, `proposes`, `updates`, `neutral` | Use `disrupts` when the exchange reveals a wrong or incomplete shared mental model; use `proposes` when it opens a new evaluative space; use `updates` when it adds information without revealing misalignment; use `neutral` otherwise. |
| `smm_dimension` | `task_understanding`, `strategy`, `roles`, `constraints`, `goals`, `none` | Choose the shared-mental-model dimension most directly affected. |
| `smm_perturbation` | `true`, `false` | Set to `true` whenever `smm_impact` is `disrupts` or `proposes`. |
| `onset_seconds` | Numeric | Event start time in meeting seconds. |
| `duration_seconds` | Numeric | Event duration in seconds. |
| `temporal_position` | Numeric in `[0, 1]` | Compute as event onset divided by total meeting duration. |
| `hit_inflection` | `true`, `false` | Set to `true` when event onset falls within ±180 seconds of any detected inflection point. |

## Versioning note

When a production prompt is finalized, replace or extend this file with the exact operational wording used in the classification step so the coding process remains fully reproducible.
