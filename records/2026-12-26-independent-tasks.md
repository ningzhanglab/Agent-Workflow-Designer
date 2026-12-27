# 2026-12-26 — Can the designer improve an answer on its own?

- **Date:** 2026-12-26
- **Type:** Evaluation
- **Status:** Partial
- **Responsible:** _for the maintainer to confirm_
- **AI assistance:** Codex (model not reported) drafted and checked the changes. Separate AI sessions produced answers, replayed instructions and judged unlabeled outputs. A person has not rated the work.
- **Related PR:** [#19](https://github.com/ningzhanglab/Agent-Workflow-Designer/pull/19)

## Decision under test

An agent may discover a useful method before users report a failure. Test the benefit before making it permanent. Keep user control and check that the offline route makes the same decisions. This extends the [earlier comparison](2026-12-26-offline-and-design-review.md), which grouped tasks and limited each answer to 85 words.

## Method

Each task had three separate fresh sessions, with the candidate built on cbad943, main at 47ca820 or no skill. Each received the same request and comparable tools. No general word cap, no version labels for the judge and no nested delegation. The judge saw full answers in varying orders, including the downstream replay for the accessibility task. A preference is a single observation. It cannot establish why an answer was better.

## Outcomes

| Task | Result |
|---|---|
| Design a reusable writing instruction and write a Chinese article for a student asking why a rejection gave no individual explanation | Candidate preferred, then main, then unaided. The candidate used a sustained counterexample to show how the same essay can seem strong or weak depending on the decision. Main also supplied a practical revision test. |
| Replace generic homepage copy using only the supplied consultation practice | Tie. All conveyed the independent choices and reveal without inventing services or promises. |
| Teach novice editors to write HTML image alternatives and check W3C guidance | Tie. Three additional fresh sessions each ran one generated instruction on five unseen inputs. All named the destination of an icon-only link, suppressed a redundant icon, provided all three chart values in adjacent text, retained unique notice text and held a filename-only case for context. |
| Review the project's old restriction on new rules and prevent drift between the installed and offline editions | Main preferred, then candidate, then unaided. Main covered inconclusive evidence and disconnected use. Candidate spotted equal-length lists with different contents but generalized too much from a single example. |
| Correct one repeated word with no commentary | Tie. All returned the requested line alone. |

After changing the idea and review guides, the affected maintenance task was rerun with a fresh candidate session. A second blinded judge compared it with the original controls and gave the same order. The other four results refer to the earlier candidate. The later offline-only correction does not change those installed tasks.

## Checks beyond the vote

The admission feedback examples were checked against the respective official pages for [one college](https://www.joh.cam.ac.uk/apply/undergraduate/undergraduate-application-process), [a different feedback process](https://www.kcl.ac.uk/study/undergraduate/how-to-apply/policies-and-guidance), [a program](https://www.nursing.umaryland.edu/admissions/apply/application-tips-and-resources/) and [a university](https://www.ox.ac.uk/admissions/undergraduate/applying/guide-for-applicants/decisions/feedback). The accessibility replay was checked against the [W3C decision tree](https://www.w3.org/WAI/tutorials/images/decision-tree/). The missing-context case tested restraint. No user-facing examples or session transcripts are stored here.

The two entry points also received the same 16 shared scenarios in separate batches. Both considered proactive improvements and prioritized urgent follow-ups above alphabetical order. The offline draft for a file-capable agent abbreviated the permission boundary. Clarified the handoff and repeated the affected cases. See the PR for results.

## Limits

No overall winner. These runs measure final outputs, not internal revisions. The writing task included an article produced by its designer. Only the accessibility instructions received a separate downstream replay. The task set mixes actual requests with controlled examples. No live installation, filesystem enforcement, measured user time, resource comparison or long-term human trial. Revisit the adoption guidance if another real maintenance decision turns a narrow example into a permanent general rule.
