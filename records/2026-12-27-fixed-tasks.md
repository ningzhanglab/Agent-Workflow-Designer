# 2026-12-27 — Does starting from the field improve the design?

- **Date:** 2026-12-27
- **Type:** Decision and evaluation
- **Status:** Evaluated
- **Tags:** evaluation, field-expertise, fixed-tasks
- **Responsible:** _for the maintainer to confirm_
- **AI assistance:** Claude (`claude-opus-5-6`) wrote the tasks and the change, ran the sessions and drafted this record. A separate AI session scored unlabeled answers. A person has yet to assess the answers or real use.

## Why

#23 to #25 changed behavior without a behavior trial. #24 also dropped "professional standards" from the opening check to save words. "Start from how an expert does the job" was a direction with no visible step, and a self-review done under it still skipped the field's first question, whether the skill improves results.

## Change

Before designing important or reusable work, write a few lines on what an expert decides first, what rules the job out and what beginners get wrong. Give the deciding check its own step. Restore the professional standards check for every request. Think this through before asking the user questions.

## Method

The [five tasks and checks](../tests/core-tasks.md) were written before the change. Six fresh sessions answered all five, two each with the candidate, main at 4310fca and no skill. A separate session scored shuffled answers.

| Condition | Task 1, unfamiliar field (10) | Tasks 2 to 5 (24) | Total (34) |
|---|---|---|---|
| Candidate | 10, 10 | 24, 24 | 34, 34 |
| Main | 8, 9 | 23, 23 | 31, 32 |
| No skill | 8, 5 | 24, 24 | 32, 29 |

Both candidate runs settled whether the item suits the job and is free before pricing. One main run allowed a price while suitability was unknown, and the other never asked about saw experience. Main gave no clear overall gain over no skill. The reviewer ranked the candidate runs first and second on tasks 1, 3 and 4. Replies with either skill version were about a quarter longer than without.

## Limits

Two runs per condition from one model family and one reviewer. Candidate answers often open with the practitioner's view, so the labels could be guessed. Tasks 2, 4 and 5 reached or nearly reached full marks everywhere and cannot show improvement. Tasks 2 to 5 differ by single points that may be noise. The offline prompt received the same wording but was not run. No live use, human scoring or time measurement.
