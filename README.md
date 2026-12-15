# CourtVision Evals

**Can an AI agent make the same tough calls as a basketball selection committee?** CourtVision is a series of small experiments about basketball judgment. Each one separates the quality of the explanation from the decision or outcome we can measure.

## 01 · Bracketology — try the bubble challenge

Eight anonymous teams. Four at-large bids. Would you take a team with six top-tier wins over one with a better NET ranking and just one such win?

Run from the repository root with Python 3.10 or newer. No packages, API key or network access required.

```sh
python3 bracketology.py --play
```

Enter four different letters separated by spaces. The reveal shows the teams you selected, who got in, and how you did against picking the four lowest NET ranks.

### Try a model

1. Run `python3 bracketology.py --prompt` and paste only its output into a fresh model conversation without browsing.
2. Save the first response and model name. Score its four letters using `python3 bracketology.py --picks A B C D`, replacing the example letters.
3. Check the explanation against the table. Did the model invent a schedule, injury or reason for the committee’s vote?

Run `python3 bracketology.py` for the baseline alone and `python3 -m unittest -v` for offline tests.

<details>
<summary>2025 replay results and sources (spoilers)</summary>

**NET matched 2 of 4 bids.** It picked North Carolina and Texas correctly, but picked Ohio State and Boise State over Xavier and San Diego State. No AI score has been recorded. The prototype supports manual model submissions. Automated model calls and Phoenix tracing are planned.

The [March 16 NET archive](https://bracketologists.com/date/2025-03-16) supplies the ranks and Division I quadrant records. [Selection Sunday reporting](https://www.si.com/college/boise-state/basketball/ncaa-tournament-selection-show-boise-state-left-out-for-first-time-since-2021-01jpggqh4mz0/) identifies the last four in and first four out. Games outside Division I are excluded from the quadrant totals.

We chose the eight teams after the announcement. This measures agreement on a known shortlist. It cannot establish forecasting accuracy, prove a team deserved a bid, or explain the committee’s votes. A model might recognize the statistics even with names removed.

</details>

## Does more evidence change the decision?

Compare three views of the same eight teams using one model. This first increment works offline with manual responses.

```sh
mkdir -p local
python3 context_eval.py > local/trial.json
```

1. Open the trial file. Fill in the model and a trial name. Use the same model settings in three fresh chats with browsing disabled. Send only the decoded prompt for each condition (NET, quadrants, both). To print a clean prompt, use the command below with each condition name.
2. Keep each first answer in the corresponding answer field. Use JSON newline escapes, for example `"A B C D\nExplanation here"`. Keep any invalid responses for review. The scorer rejects incomplete trials. Record failures separately and avoid silently replacing them.
3. Before scoring, check which claims each prompt supports. Then run the comparison.

```sh
python3 -c 'from context_eval import *; print(prompts(load_profiles())["net"])'
python3 context_eval.py --score local/trial.json
```

The output separates the NET sorting rule from the model given NET alone. Added and dropped IDs compare each response with the model’s NET picks. Matches count agreement out of four. Prompt hashes identify the exported text. This manual workflow cannot verify what was pasted. One replay can reveal a changed decision but cannot establish general improvement.

Next steps are an opt-in OpenAI runner with a cumulative $5 budget, Phoenix review of grader disagreements and bounded prompt experiments with human approval. See the [research plan](spec/requirements.md).

## Experiment roadmap

| Experiment | Question | Benchmark |
|---|---|---|
| 01 · Bracketology | Who earns a bid, and eventually what seed? | Committee picks versus NET order |
| 02 · Game predictions | Can the agent forecast winners and scores? | Winner accuracy and mean absolute score error versus a statistical baseline |
| 03 · NBA Draft | Can it anticipate front-office choices? | Draft position error versus a pre-draft consensus |
| 04 · NBA careers | Can it identify overlooked prospects? | Ranking by first four seasons of VORP versus draft order |

Only the 01 bubble replay is implemented. Each future experiment needs its own dated inputs and outcome definitions.

[Walkthrough](spec/playback.md) · [Requirements](spec/requirements.md) · [Design](spec/design.md) · [Tasks](spec/tasks.md)
