# Four bids left · A three-minute walkthrough

## 1. Make the call

You and a friend disagree about what matters more on Selection Sunday. One values wins over strong opponents. The other values avoiding damaging losses. Run `python3 bracketology.py --play` from the repository root. Each person should write down four letters before anyone submits.

Compare A and B. A has six Q1 wins. B has one, a stronger NET rank and an 8–2 Q2 record. Neither lost in Q3 or Q4. Which would you defend if only one spot remained?

## 2. Give a model the same choice

Run `python3 bracketology.py --prompt`. In a fresh conversation, provide only that text. Record the first four picks and the explanation. Run `python3 bracketology.py --picks A B C D` with the actual letters. Record any invalid answer before requesting a correction.

## 3. Reveal the tradeoff

A was West Virginia. B was Xavier. Xavier got a bid and West Virginia missed. The comparison illustrates a tradeoff. It cannot establish which factor decided the vote.

The four best NET ranks matched two committee picks. Compare your missed teams with the model’s. Did either of you get the same score by making different mistakes?

## 4. Review the evidence

Read the explanation without the score if possible. Mark each factual claim supported, contradicted or unavailable. A claim about road wins is unavailable here. An explanation that B had more Q1 wins than A is contradicted.

A well-supported disagreement with the committee can pass the evidence check. A correct selection with invented facts fails it. Keep these two judgments separate when the review moves into Phoenix.

For the next experiment, choose one missing piece of evidence and explain how it could change a decision. Freeze that hypothesis before looking at another season.

## 5. Did the extra evidence help?

Give one fresh session NET alone, another quadrant records alone and a third both. Save each first response. Before revealing team names, check the closest-call explanation against only the columns that session saw. Which claims were impossible to verify? Then reveal the bids. Did extra evidence change a pick, improve the explanation, both or neither? Repeat on independent seasons before drawing conclusions.
