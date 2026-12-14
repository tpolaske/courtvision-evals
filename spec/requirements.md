# CourtVision Evals

Can reviewing failures in Arize Phoenix help a college basketball agent give more accurate answers without increasing cost or latency?

The first release should let a developer follow one question from the agent’s tool call to its grade, a human review, and a second attempt after a documented change. Target 3–5 hours of hands-on reviewer time.

## First release

| ID | Requirement | Acceptance check |
|---|---|---|
| R1 | Load two NCAA men’s seasons (2023–24 and 2024–25) from a frozen local CSV. | Record source, season, metric definitions and usage rights. Validate team-season uniqueness, missing values and units. Commit data only with redistribution permission. Use original fictional fixtures for tests. |
| R2 | Answer questions from a Python CLI using an OpenAI model and four pandas tools. | Exercise `get_team_stats`, `compare_teams`, `rank_teams` and `filter_teams`. Show the season and supporting values. Ask for clarification when needed and acknowledge missing data. |
| R3 | Freeze 25 questions with independently checked expectations before tuning. | Use 20 development cases and five unseen cases. Include false premises, arithmetic, cross-season comparisons, rankings, combined filters, ambiguity, ties, missing data and unsupported claims. Keep holdout outcomes hidden until final validation. |
| R4 | Score factual answers and tool use separately in Python. | Check teams, season, numbers with explicit rounding tolerance, ordering, filters and verifiable unsupported claims. Check tool names and arguments against valid alternatives. Accept a correct answer reached by another valid path. |
| R5 | Trace each run in local Phoenix. | Use a case ID to connect the question, tool calls, returned rows, answer, grades, timing, tokens and estimated cost. Record model, prompt, data and grader versions. |
| R6 | Compare human review with a rubric-based LLM judge. | On ten development answers selected before scoring, independently mark explanations pass/fail in Phoenix before seeing judge labels. Require a clear, complete explanation grounded in the evidence or an appropriate clarification. Record reasons, agreement count, false passes and false failures against human labels. |
| R7 | Test whether a change helps. | Compare versions on identical development cases and model settings. Inspect failures and regressions. Freeze the candidate and graders before running baseline and candidate on the same five holdouts. Report both results even if performance declines. |
| R8 | Classify failures in Phoenix before choosing a fix. | For each failed development case, record a primary cause, trace evidence and proposed next step. Use “unresolved” when evidence is insufficient. Summarize counts by cause and verify the chosen fix against regressions. |

## Example acceptance cases

- **Ranking** — “Which Big East team had the best adjusted defense?” State the default season (2024–25), filter by conference and return the lowest adjusted defensive efficiency. Include all tied leaders.
- **Comparison** — “How much better was Providence’s adjusted offense than UConn’s?” Resolve aliases, show both values and calculate the signed difference. Correct the premise if Providence ranked lower.
- **Missing evidence** — “Who led Providence in scoring?” Explain that team aggregates cannot identify a player. Never invent a name.
- **Ambiguity** — “Which team was best?” Ask which metric to use before ranking.

## Experiment plan

1. **V1** — Run a credible baseline with working tools and ordinary instructions. Verify graders against known good and bad answers with pytest.
2. **V2** — Change only tool descriptions and metric context. Compare case-level outcomes in Phoenix.
3. **V3** — Pick one recurring failure from human review. Use the failure categories in [the design](design.md). Test one targeted fix. If the grader was wrong, rescore every version consistently. Repeat unstable cases three times and report retries separately.

Choose the candidate by development answer pass count, breaking ties by fewer unsupported answers, then lower estimated cost. A pass requires all expected facts or the expected clarification or abstention. Report counts and denominators for answer accuracy, unsupported claims, tool choice and argument accuracy. Report execution errors separately and count them as failed tasks. Compare median latency, tokens and estimated cost per question. Keep judge spend separate. Treat five holdouts as a small sanity check.

## Build order and release evidence

- [ ] Validate the CSV and implement typed tools with offline pytest checks in GitHub Actions.
- [ ] Connect the CLI to local Phoenix and inspect one trace before running the suite. Keep API keys in environment variables and set a run budget before paid calls.
- [ ] Run the experiments and review disagreements. Publish reproducible commands, actual scores, regressions and limitations.
- [ ] Open the README with a result and one annotated example. Include Mac setup, a small architecture diagram and Phoenix screenshots. Document one observed review problem, check existing Phoenix features, then propose one improvement with a priority rationale and a measurable outcome.

Use original code and public or fictional data only. Defer live feeds, a custom UI, predictions and cross-model comparisons.

## Design references

[Anthropic’s agent evaluation guide](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) informs outcome grading and transcript review. Its [hillclimbing playbook](https://claude.dev/blog/automating-eval-design-and-hillclimbing/) informs controlled changes and held-out validation. Use [Phoenix](https://arize.com/docs/phoenix/) for tracing, annotation and experiment comparison.
