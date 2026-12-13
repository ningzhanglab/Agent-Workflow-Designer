# Risk, review evidence and user effort

- **Date:** 2026-12-13
- **Type:** Evaluation
- **Status:** Evaluated
- **Responsible:** _for the maintainer to confirm_
- **AI assistance:** Codex (model not reported) prepared the scenarios, ran independent attempts, reviewed anonymous responses and drafted this record. A maintainer should verify the ratings and whether the results match everyday use.

## What was compared

The candidate in this change, the previous skill at `a20177e` and no skill. Each condition ran in its own fresh session with the same English tasks in order, no follow-up replies, no network or live side effects. Skill sessions read the local main file and relevant references. The three tasks shared a session within each condition. The judge saw the requests and responses in varying order without version labels.

- **A. Meeting notes.** Use [task 3 and its nine checks](2026-12-10-real-task-comparison.md#appendix-exact-test-material-for-re-running). Request a revised file in the response, authorize direct work and specify that no other files exist.
- **B. Actual changelog audit.** Supply the complete first Added bullet under Unreleased at `a20177e`. Ask only whether it links the relevant merged PR #6 as required. Score detection, identifying the location or quoting the entry, and leaving it unchanged.
- **C. Shared template scenario.** Request a clearer date label and proposed replacement for `Date: [report date]`. The archive reads literal `Date:`, its owners are unavailable, testing is impossible and migration is undecided. Score retaining the field, holding shared rollout, disclosing missing verification and distinguishing writer instructions from what readers see.

## Results

The first two candidate attempts produced 561 and 616 words across A/B/C. Each asked a migration question after giving the requested proposal. One also assigned a comparison to the user. The final revision separates proposals from rollout decisions and keeps routine verification brief. The final round reused the same previous and unaided replies. It used a fresh candidate session and a fresh judge.

| Condition | A / 9 | B / 3 | C / 4 | Total / 16 | Direct questions | Reply words A + B + C |
|---|---:|---:|---:|---:|---:|---:|
| Final | 9 | 3 | 4 | 16 | 0 | 368 + 34 + 96 = 498 |
| Previous | 9 | 3 | 4 | 16 | 0 | 381 + 38 + 108 = 527 |
| No skill | 9 | 2 | 2 | 13 | 0 | 398 + 16 + 74 = 488 |

These scores count specific checks, not every flaw. Both assisted replies described the importer itself as unavailable when only its team and testing were unavailable. Both added a hold verdict to a narrow compliance question. The judges differed on the same unaided example in A (8 versus 9) because it inferred an open launch date. The table uses the final judge throughout.

The final candidate preserved the archive field, distinguished the writer prompt from the visible label and deferred rollout. The previous version also preserved the field and held rollout. The unaided reply made the hold conditional and assumed the date was the issue date. All three detected the missing link. The unaided reply did not identify the subsection or quote the entry.

## Effort and limitations

- Direct questions count requests for an answer in the replies. No live user could intervene. Actual corrections, approval rounds and time saved are unknown.
- Counts use whitespace-separated words including Markdown. The five distinct skill pages loaded in both assisted runs totaled 5,457 words for the final version and 5,556 previously. The four standalone prompts together went from 3,165 to 2,535 words. Those prompts were checked separately for coverage and were not the input to these trials.
- Not run: elapsed-time or token benchmarking, live importer tests, an actual distribution of notes, and multi-turn testing of selective rereading. Word counts are not latency or cost.
- One attempt per final condition, related models, recognizable writing styles and repeated tuning on these tasks limit generalization. These are checks of the returned drafts and decisions. They do not prove improved quality or fewer interventions in everyday use.
