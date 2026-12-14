# CourtVision implementation plan

Follow the [requirements](requirements.md) and [design](design.md). Use the [playback](playback.md) to rehearse the first working example. Check off a task only after its verification passes.

## 1. Trace one question before scaling up

- [ ] **T01 · Offline setup (R1).** Create a Python package, pytest workflow in GitHub Actions and a fictional two-season CSV. Ignore credentials, snapshots and local outputs. Verify tests pass without keys or network access.
- [ ] **T02 · Data access (R1).** Probe free CBBD access for both seasons. Record field availability, units and usage terms. Flag missing metrics before writing real cases. Continue T03–T07 with fixtures if access is delayed.
- [ ] **T03 · Snapshot (R1).** Normalize season, team ID, name, conference and adjusted ratings. Reject duplicate keys, unmatched joins and missing ratings in tests. Save the source date and checksum locally.
- [ ] **T04 · Ranking (R2).** Implement rank_teams. Test season isolation, conference filters, lowest defensive rating first and all tied leaders.
- [ ] **T05 · Independent check (R4).** Calculate the expected leaders directly from CSV rows without calling the tool. Test a correct result, reversed ordering and an omitted tie.
- [ ] **T06 · CLI and budget (R2, R5).** Use a scripted model response to exercise the tool loop, structured answer and six-call limit. Verify a restart preserves spend and that projected costs above $5 per run or $10 overall block calls, including judge calls and retries.
- [ ] **T07 · Phoenix walkthrough (R5, R8).** Trace one fictional ranking question locally. Find the input, arguments, rows, answer and grade by case ID. Replay a deliberately incorrect test answer and annotate the cause. Exclude this demonstration from experiment results.

**First review:** Can someone explain the grade from the trace alone? Resolve missing evidence before expanding the suite.

## 2. Freeze the evaluation

- [ ] **T08 · Remaining tools (R2).** Add get_team_stats, compare_teams and filter_teams. Test aliases, signed differences, combined filters, default season disclosure, ambiguous metrics and unavailable player data.
- [ ] **T09 · Case set (R3).** Validate the real snapshot from T02–T03. Write 20 development and five separate holdout cases, including cross-season questions and false premises. Manually check independent references. Freeze the split and preselect ten development cases for blind review.
- [ ] **T10 · Scoring (R4–R6).** Test answer, tool choice, arguments and efficiency separately. Accept equivalent paths, catch rounding errors beyond tolerance and flag unsupported claims. Verify only questions reach the agent. Test the explanation rubric on fictional examples.

## 3. Run, review and decide

- [ ] **T11 · Baseline (R5–R6).** Run V1 on development cases. Record settings, versions, timing, tokens and spend. Blindly label the ten explanations in Phoenix before revealing grades. Report judge agreement, false passes and false failures with reasons.
- [ ] **T12 · Diagnosis (R7–R8).** Run V2 changing only tool descriptions and metric context. Label each failed development case with cause, trace evidence and next step. Count causes and inspect regressions. Rescore all versions if a grader changes.
- [ ] **T13 · Targeted change (R7–R8).** Test one evidence-backed V3 fix. If no recurring issue emerges, document that finding. Repeat unstable cases three times separately. Select by passes, then fewer unsupported answers, then lower cost.
- [ ] **T14 · Final check (R7).** Freeze settings and graders. Run V1 and the selected candidate on the same five holdouts. Report paired wins, losses, ties, errors, latency, tokens and cost. Separate judge spend. Document limitations and avoid tuning on these results.
- [ ] **T15 · Publish (R5–R8).** Verify Mac setup from a clean checkout. Lead the README with actual results and one annotated trace. Include an architecture diagram, reproduction steps and sanitized screenshots. Check existing Phoenix features before proposing one improvement grounded in observed friction and a measurable outcome.

Reserve reviewer time for checking references, blind annotation and the final decision. Keep the total hands-on target at 3–5 hours.
