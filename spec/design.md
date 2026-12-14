# Experiment 01 design

## Replay boundary

The first experiment asks which four teams were selected from a known eight. The last four in and first four out are retrospective groups. Membership itself reveals information. Treat the entire replay as development material.

1. Load [profiles](../data/profiles.csv) keyed by anonymous ID. NET is an ordinal rank. The four records are Division I wins and losses by quadrant. The [README](../README.md) links to the historical sources.
2. Present identical evidence in interactive and model modes. Require a four-ID set. The prompt path never reads [outcomes](../data/outcomes.csv). The files are public, so this is a convenience for blind review, not a security boundary.
3. Pick the lowest four numerical NET ranks for comparison. All ranks in this snapshot are distinct.
4. Join outcomes by ID for the reveal. Score the size of the intersection with committee picks. A missed selection and its replacement count as one lost match. Keep explanation quality separate.

## From replay to agent

Start with a small Python tool loop for résumé lookup, comparison, ranking and filtering. Supply only the frozen snapshot. Validate team, season, metric and tool arguments. Cap tool calls at six per question. Use fictional fixtures to test errors and keep licensed snapshots local.

Use 20 development prompts and five untouched prompts on a separate season. Freeze eligibility rules, dates, data checksum, model settings and grader version. Keep labels outside the agent input. Record each first answer before any retry. Anonymity reduces obvious cues but cannot eliminate model recall.

In Phoenix, link each case to tool inputs, rows, claims, score, latency, tokens and estimated spend. Independently verify numeric claims. Accept alternative valid tool paths. Review ten preselected answers blind using the same evidence and rubric as the judge. Require accurate, complete support and explicit uncertainty. Report false passes and false failures against human review.

Compare V1 to V2 with only descriptions and context changed. Choose a recurring failure for V3. Distinguish reasoning, arguments, implementation, missing context, data, grading and environment failures. Leave uncertain cases unresolved. Rescore all versions after grader changes. Compare the frozen candidate with V1 on the untouched cases. Report small samples as exploratory.

## Scope across experiments

Reuse the case ID, dated evidence, prediction, outcome and review record. Change the scoring function for each [roadmap question](../README.md). No shared framework is needed until a second experiment runs.
