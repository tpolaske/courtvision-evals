# CourtVision requirements

The [series](../README.md) asks two different questions. Can an agent reproduce a human decision? Can its judgment predict later performance? Experiments 01 and 03 measure agreement with selectors. Experiments 02 and 04 measure future results.

## 01 · First playable release

| ID | User need | Acceptance check |
|---|---|---|
| R1 | As a fan, I want to make the bubble call myself. | Show eight anonymous résumés with NET and Q1–Q4 records. Accept exactly four distinct IDs before revealing names. |
| R2 | As an evaluator, I want to give the same evidence to a model. | Export a standalone prompt without names, year or decisions. Score the submitted set independent of order. |
| R3 | As a reviewer, I want a comparison I can reproduce. | Show committee matches out of four, extra picks and missed bids alongside the NET baseline. Include dated sources, limitations and offline tests. |

## 01 · Next evaluation milestone

- **R4 — Real prediction.** Define a candidate rule and bid count using only information available at a recorded cutoff. Exclude automatic qualifiers and document unresolved conference tournaments. Freeze a separate season before tuning. Require broader candidates for seed predictions.
- **R5 — Evidence.** Validate the source date, rights and coverage of schedule strength, road wins, bad losses, conference performance and advanced metrics. Report missing evidence explicitly. Avoid assuming fixed committee weights.
- **R6 — Measurement.** Score selection, factual support, tool use and efficiency independently. Record invalid outputs. For seeds, report coverage and absolute error on correctly selected teams. Keep bracket placement and game outcomes out of the selection score.
- **R7 — Review.** Compare a baseline agent, improved context and one failure-driven fix in local Phoenix. Blindly review ten explanations before seeing judge labels. Report disagreement counts, regressions, latency and cost. Limit spend to $5 per run and $10 total.
- **R8 — Learning.** For every reviewed failure, record evidence, likely cause and next check. Publish one annotated example and a product observation grounded in actual review.

Defer full bracket construction, live forecasts and calibrated probabilities. Keep experiments 02–04 on the roadmap until 01 has a reproducible evaluation.
