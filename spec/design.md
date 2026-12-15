# Experiment 01 design

## Replay boundary

The first experiment asks which four teams were selected from a known eight. The last four in and first four out are retrospective groups. Membership itself reveals information. Treat the entire replay as development material.

1. Load [profiles](../data/profiles.csv) keyed by anonymous ID. NET is an ordinal rank. The four records are Division I wins and losses by quadrant. The [README](../README.md) links to the historical sources.
2. Present identical evidence in interactive and model modes. Require a four-ID set. The prompt path never reads [outcomes](../data/outcomes.csv). The files are public, so this is a convenience for blind review, not a security boundary.
3. Pick the lowest four numerical NET ranks for comparison. All ranks in this snapshot are distinct.
4. Join outcomes by ID for the reveal. Score the size of the intersection with committee picks. A missed selection and its replacement count as one lost match. Keep explanation quality separate.

## First increment · controlled context comparison

Use the existing eight-team replay as a smoke test. Export three independent prompts with stable IDs in identical order. Only the evidence columns and their definitions vary. Run each in a fresh session with identical settings and save the first response. Record model, trial, condition, prompt hash, picks and closest-call explanation. Reject duplicate or missing conditions. Keep evaluation labels out of prompt generation.

Report selected sets, committee matches and changed picks relative to NET-only model input. Show the deterministic NET ranking separately. A model given NET alone may choose differently from the sorting rule. Three views of one shortlist are one case. Never optimize on this replay and call it a holdout.

## From replay to agent

Start with a small Python tool loop for résumé lookup, comparison, ranking and filtering. Supply only the frozen snapshot. Validate team, season, metric and tool arguments. Cap tool calls at six per question. Use fictional fixtures to test errors and keep licensed snapshots local.

Use 20 development prompts and five untouched prompts on a separate season. Freeze eligibility rules, dates, data checksum, model settings and grader version. Keep labels outside the agent input. Record each first answer before any retry. Anonymity reduces obvious cues but cannot eliminate model recall.

In Phoenix, link each case to tool inputs, rows, claims, score, latency, tokens and estimated spend. Independently verify numeric claims. Accept alternative valid tool paths. Review ten preselected answers blind using the same evidence and rubric as the judge. Require accurate, complete support and explicit uncertainty. Report false passes and false failures against human review.

Compare V1 to V2 with only descriptions and context changed. Choose a recurring failure for V3. Distinguish reasoning, arguments, implementation, missing context, data, grading and environment failures. Leave uncertain cases unresolved. Rescore all versions after grader changes. Compare the frozen candidate with V1 on the untouched cases. Report small samples as exploratory.

## Scope across experiments

Reuse the case ID, dated evidence, prediction, outcome and review record. Change the scoring function for each [roadmap question](../README.md). No shared framework is needed until a second experiment runs.

## Promotion and review

Follow [Anthropic’s hillclimbing methodology](https://claude.dev/blog/automating-eval-design-and-hillclimbing/). Check grader behavior on known examples first. Fix the rubric before comparing variants. In Phoenix, annotate claims as supported, contradicted or unverifiable before revealing agreement with selectors. Compare judge and human labels on the same examples. A missing or invalid prediction counts as a failed task.

An optimizer may inspect development traces and propose one prompt or tool-description edit. The runner applies it in isolation and reruns paired cases. Advance a candidate for human review only if total matched bids increases without more unsupported explanations or invalid responses. Report cost and latency tradeoffs. Reject ties. Stop after three attempts or when funds are insufficient. Validate the frozen finalist once on untouched seasons. Never let the optimizer change labels, grading code, budgets or production settings.

Paid execution stays opt-in. Before each OpenAI request reserve a conservative upper bound against a persistent $5 project ledger. Include prior runs, judges, retries and optimizer calls. Block requests with missing prices or insufficient funds. Manual submissions have unknown API cost. Keep credentials and raw traces local.
