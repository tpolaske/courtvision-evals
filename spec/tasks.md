# Implementation checklist

## 01 · Offline replay

- [x] R1 — Capture eight 2025 profiles and separate bid labels. Link the dated sources.
- [x] R1–R2 — Run the interactive challenge and export a blind prompt.
- [x] R3 — Verify the NET baseline and show extra and missed picks.
- [x] R2–R3 — Test input isolation, invalid picks, reversed order and score extremes offline.

## 01 · Next small steps

- [x] R9 — Export three blind evidence variants and verify offline comparison with synthetic responses.
- [ ] R9 — Collect the first real paired trial and inspect changed picks.
- [ ] R7 — Add an opt-in OpenAI runner with a persistent $5 project limit. Verify budget exhaustion, retry charging and restart behavior with mocks.
- [ ] R10 — Test all four combinations of correct or incorrect picks and supported or unsupported explanations. Blind the reviewer to outcome labels.
- [ ] R11 — After validating graders and collecting independent cases, run at most three isolated trials. Verify rejected changes leave the baseline untouched and promotion needs human approval.

- [ ] R2 — Run one fresh model conversation with the exported prompt. Save its first output, model, date and score. Review the closest call using [playback](playback.md).
- [ ] R4–R5 — Verify free historical access and usage rights. Reconstruct one season from a documented pre-announcement cutoff. Freeze eligibility and bid counts before viewing outcomes.
- [ ] R5 — Add one validated metric at a time. Test joins, dates and missing values. Keep unsupported metrics out of prompts.
- [ ] R6 — Build typed résumé tools and independent reference checks. Cover false premises, missing data, ties and ambiguous questions. Automate offline tests in CI.
- [ ] R7 — Verify Phoenix usage totals against the project ledger. Trace one case through local Phoenix before scaling.
- [ ] R6–R8 — Freeze 20 development and five holdout prompts. Run V1, blind review, V2 and a targeted V3. Evaluate the frozen candidate against V1 once on the holdout.
- [ ] R8 — Publish actual results, limitations, one redacted trace and one observed review problem. Check existing Phoenix features before proposing a fix.
- [ ] R4–R6 — Extend to seeds only after sampling a wider range of teams and verifying seed labels.

Experiments 02–04 remain [future work](../README.md).
