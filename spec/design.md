# CourtVision Evals design

A reviewer should be able to explain why an answer failed, which change followed, and whether it helped on unseen questions. See [requirements](requirements.md) for acceptance criteria.

## One local Python application

```mermaid
flowchart TD
  Import[One-time CBBD import] --> CSV[Frozen local CSV]
  CSV --> Tools[Four pandas tools]
  CSV --> Reference[Independent reference calculations]
  Cases[Versioned cases] -->|Question only| Agent[CLI and OpenAI tool loop]
  Agent <--> Tools
  Agent -->|Answer and tool calls| Grades[Python graders]
  Reference --> Grades
  Grades --> Phoenix[Local Phoenix experiment]
  Agent -->|Trace| Phoenix
  Phoenix --> Review[Human review and failure labels]
```

**Data.** First verify that a free [CBBD key](https://collegebasketballdata.com/key) can retrieve team IDs, names, conferences and adjusted offensive and defensive ratings for 2023–24 and 2024–25. If a field is unavailable, flag affected cases before freezing the suite. Join on team ID and season ending year. Reject duplicates, unmatched teams and invalid units. Save a checksum, retrieval date and metric definitions. Keep raw data, local results and keys out of Git. Publish the importer, fictional test fixtures and original analysis under the [provider terms](https://www.collegebasketballdata.com/terms).

**Agent.** Use a small OpenAI client loop with typed arguments for `get_team_stats`, `compare_teams`, `rank_teams` and `filter_teams`. Each call takes an explicit season. Resolve aliases before lookup. Return team IDs, season, values and units. Limit each question to six tool calls and record exhaustion as an execution failure. Return a short answer plus structured claims for grading.

**Answer policy.** Default an omitted season to 2024–25 and disclose it. Ask when the team or meaning of “best” is ambiguous. Check a comparison’s premise before explaining it. Decline player questions and predictions unsupported by the snapshot.

## Evaluation contract

Freeze 20 development and five holdout questions. Each case specifies an ID, split, question, expected behavior, reference facts, tolerance and acceptable tool arguments. Compute references directly from the snapshot without importing agent tools. Manually check expected answers before tuning. Keep references and holdouts out of the agent prompt.

Score three dimensions separately.

- **Outcome** — Check the expected answer, clarification or abstention. Verify entities, season, values, ordering and ties. Flag contradictions between prose and structured claims for review.
- **Execution** — Check tool choice and arguments against allowed alternatives. Record unnecessary calls separately so valid paths can still pass.
- **Efficiency** — Record calls, tokens, elapsed time and estimated cost. Use a $5 default run budget with a $10 project ceiling. Track spend across runs including judge calls and retries. Stop before a request whose estimated upper bound exceeds the remaining allowance.

## Review in Phoenix

Use one experiment per version and one trace per case and trial. Link model calls, tool inputs and results to the answer and grades. Record the model settings, prompt version, CSV checksum and grader revision.

Preselect ten baseline development cases across question types. The reviewer labels each explanation before seeing judge scores. Give the judge the question, answer, evidence and same binary rubric. Pass only if the explanation addresses the request, supports its claims and handles uncertainty appropriately. Require a short reason. Report agreement out of ten and list false passes and false failures relative to the reviewer. Investigate disagreements before editing the rubric.

For each failed development case, record one primary cause, a trace reference and the next check. Use **unresolved** if evidence is inconclusive.

| Cause | Evidence to look for |
|---|---|
| Reasoning | Correct retrieved values but wrong arithmetic |
| Tool selection or arguments | Wrong season passed despite explicit request |
| Tool implementation | Correct arguments but ranking disagrees with an independent calculation |
| Instructions or context | Missing or conflicting definition of a metric |
| Data quality | Missing or mislabeled source row |
| Evaluator | Valid answer rejected by the reference or rubric |
| Environment | Timeout or service error |

**Example diagnostic.** If the agent names the worst defense as the best, inspect the returned rows. If the tool sorted defensive efficiency descending despite an ascending request, fix the tool. If the rows were correct and the model picked the last row, inspect the instructions and reasoning. If the answer was right but the reference ranked higher values first, fix the grader and rescore every version.

## Experiment decision

Run V1 with working tools, then V2 changing only tool descriptions and metric context. Use failure counts and trace evidence to choose one V3 fix. Compare paired development outcomes and repeat unstable cases three times separately. Rank by pass count, then fewer unsupported answers, then lower cost. Flag increases in unsupported answers, median latency or cost per question as tradeoffs.

Freeze the candidate and graders before comparing V1 and the candidate on the five holdouts. Report raw counts, regressions and unchanged results. Keep judge costs separate. Publish one annotated example and one observed Phoenix workflow problem with a proposed improvement and success measure. Defer a hosted UI, automated tuning and model comparisons.
