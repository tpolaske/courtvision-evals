# CourtVision playback · Can I trust this ranking?

A five-minute walkthrough for the [first review](tasks.md). All teams, numbers and responses below are fictional. This is a rehearsal script. Replace the example with a real trace for the published case study.

## 1. The analyst needs a shortlist

> “Which Harbor Conference team had the best adjusted defense in 2024–25?”

I’m preparing a scouting report. I need to know whom to study and why. I’ll check the season, conference, rating and any ties before I use the answer.

| Team | 2023–24 | 2024–25 |
|---|---:|---:|
| North College | 94.0 | 96.2 |
| East State | 98.1 | 91.4 |
| Bay University | 97.0 | 91.4 |

Adjusted defensive rating measures points allowed per 100 possessions after adjustment. Lower is better.

**Expected answer**

> East State and Bay University tied for the best adjusted defense in the Harbor Conference in 2024–25. Both allowed an adjusted 91.4 points per 100 possessions.

**Try a follow-up as a separate question.** Ask “Who was best in the Harbor Conference?” The agent should ask which metric matters. Ask specifically for defense without naming a season and it should disclose its 2024–25 default.

## 2. The developer needs to locate the failure

> “The answer says East State. That sounds right. Why did the grader fail it?”

Open the case in Phoenix. Inspect the question, then the ranking arguments, returned rows and final answer. The reference calculation reads the CSV independently. It expects two teams.

| What the trace shows | What to check next |
|---|---|
| The model requested 2023–24 | Inspect how the requested season became a tool argument. |
| The tool received 2024–25 and returned only East State | Replay the tool directly and inspect how it handles ties. |
| The tool returned both leaders and the answer named one | Inspect how the agent summarized the rows. |
| The answer named both leaders and the grader expected one | Check the reference for a discarded tie and rescore affected runs. |

For this rehearsal, take the third path. The outcome fails for completeness even though the ranking call was correct. A single overall score would hide that distinction.

## 3. The reviewer needs to judge the explanation independently

> “Would I let a scout rely on this answer?”

Before revealing automated grades, read the question, evidence and answer. Record a pass or fail and one sentence explaining why. Save the decision before comparing labels.

**Example human note** — “Fail. The answer leaves Bay University off the shortlist even though it shares the lowest rating.”

If the judge passed the explanation, record a false pass relative to the reviewer. Check whether the rubric requires all tied leaders. A disagreement is a reason to inspect both judgments. Keep the agent failure separate from any grading error.

## 4. The experiment owner needs to decide what to change

> “If we fix this example, how will we know the agent improved?”

After blind review, annotate the trace with the likely cause, supporting rows and next check. Use “unresolved” if the trace does not support a diagnosis. Count similar failures across development cases.

If omitted ties recur after V2, try one V3 instruction asking the agent to include every tied leader. Keep the model and data fixed. Check whether ties improve and whether ordinary rankings regress. If a different cause dominates, follow that evidence instead.

Show the paired development results, then compare the frozen candidate with V1 on five unseen questions. Report how many answers improved, worsened or stayed the same, alongside unsupported claims, latency and cost. Five examples provide a small check on generalization.

## 5. The product manager needs evidence of friction

> “Where did the reviewer spend time figuring out what went wrong?”

Observe one review. Which evidence did the reviewer need? Where did they look? What did they have to reconstruct? Check whether Phoenix already supports a faster route.

If locating evidence repeatedly slows diagnosis, compare time to a supported diagnosis before and after a proposed workflow change. Check diagnosis accuracy alongside speed. Leave the recommendation open until a real review establishes the problem.

**Regroup question:** Can the reviewer point to the exact place where Bay University disappeared and explain which change they would test next?
