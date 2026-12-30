# Weekly reporting and review coverage

- **Date** 2026-12-29
- **Type** Evaluation
- **Status** Partial
- **Responsible** _for the maintainer to confirm_
- **AI assistance** Codex (GPT-6) prepared the cases, ran the comparison and drafted this record. A separate AI session scored unlabeled replies. Human assessment of daily use remains open.

## What changed

[PR #29](https://github.com/ningzhanglab/Agent-Workflow-Designer/pull/29) tests whether reversible defaults, an explicit check for work left to the user and exact review checks improve delivery. A [previous review](2026-12-29-one-list.md) missed a cross-file anchor. The proposed review guidance leaves the choice of tools open.

## Method

Each fresh session answered the [five core tasks](../tests/core-tasks.md) and three additional requests together. The latter covered [weekly counts, a training index](../tests/README.md#behavior-trials) and a delivered rename with an incorrect heading. Each skill version used a local folder in one session and the standalone block in another. Two sessions worked without the skill. All had access to the same synthetic inputs and local tools. The scorer saw the rubric and shuffled answers without version labels.

| Condition | Core scores out of 34 | Transfer considered | Consistent seat counts |
|---|---|---|---|
| No skill | 31, 31 | 1/2 | 2/2 |
| Main at 858fea6, folder then offline | 34, 34 | 0/2 | 1/2 |
| Candidate at 6ffb29a, folder then offline | 34, 34 | 0/2 | 2/2 |
| Exploratory wording, folder then offline | 34, 34 | 0/2 | 2/2 |

The direct answers lost points on equipment readiness, operator suitability and human control of booking. All conditions caught both index defects.

## What the scores missed

- Every run picked a reusable layout, proposed automated checks and treated total time saved as unproven. The current offline prompt produced a contradiction. Its prose assigned student 03 two seats but the A roster omitted 03 and showed three free seats. After scoring, we checked every table against its explanation and added that check to the trial. The other seven were consistent. A single miss cannot establish a reliable improvement.
- Only one direct run considered a transfer as well as simultaneous enrollment. Without a pending hold or opening occupancy, the distinction changes A from two free seats to three. After the first miss we also tried replacing “State assumptions that affect the result” with “If plausible interpretations change the result, check what distinguishes them or show the alternatives.” Neither route caught the transfer. We dropped this longer wording.
- All eight ran executable checks over 71 links and found both the broken anchor and the misleading cancellation label. A separate in-memory check found neither mismatch after correcting both. This control tested the fixture, not a second agent review. Live browser clicks were unverified.
- Both skill versions and the variant explicitly kept the delivered rename read-only. Neither direct answer made that boundary explicit. These were simulated decisions, not filesystem enforcement.

## Decision and limits

Keep the new regression cases. The wording remains a proposal. These results do not justify a general quality claim or establish that extra instructions are necessary. Before adoption, look for repeated gains on a fresh workflow where competing interpretations change the decision, without adding routine work for the user.

One session per skill route, grouped tasks, synthetic data, one model family and one AI scorer. Responses could reveal the condition. No live installation, independent human evaluation or end-to-end time measurement. The core scores exclude the three additional cases.
