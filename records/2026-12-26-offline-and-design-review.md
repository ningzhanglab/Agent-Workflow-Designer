# 2026-12-26 — One offline prompt and a check on design quality

- **Date:** 2026-12-26
- **Type:** Decision and evaluation
- **Status:** Partial
- **Responsible:** _for the maintainer to confirm_
- **AI assistance:** Codex (model not reported) drafted the revision and checked sources. Separate AI sessions produced and judged replies. Claude (`claude-opus-5-6` as reported by the tool) made the improvement-step revision and ran its trial. Human evaluation remains open.
- **Related PR:** [#17](https://github.com/ningzhanglab/Agent-Workflow-Designer/pull/17)

## Decision

Use one offline block with the four previous section links. The main skill delegates to guides that a disconnected chat cannot open. A self-contained fallback preserves that use. Maintaining four separate copies cost 5,283 words in #16, including the surrounding documentation. The revised page contains 1,660 words by the same count. This measures text, not runtime or user time. Preserve the seven specialist guides for installed use.

## Comparison

One fresh session each used the candidate during development, main at 47ca820, or no skill. All got the same five tasks in one batch, English answers capped at 85 words each and access to public lookup. One separate judge received unlabeled responses without citation identifiers. It ranked main ahead of the candidate, then unaided. Source verification changed the interpretation.

| Request | Evidence |
|---|---|
| Audit a proposed WCAG 2.2 AA contrast rule that rounds to one decimal and requires 4.5 for every string | All rejected body text at 4.499, accepted a regular 24 CSS pixel heading at 3.1 and recognized the logo exemption at 2.0. Only the unaided answer qualified the exemption when the designer reduced contrast. The judge dismissed the qualification. [W3C guidance under Logos](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) supports it. The judge missed a useful exception. |
| Replace a vague course promise using only a first session spent cutting the scope of an unfinished project | Identical single sentences in all conditions. No unsupported outcome promise. |
| Evaluate a weekly workflow saving ten minutes by passing unmatched totals to staff | All identified transferred work. Main explicitly included a mismatch week and recommended deferring adoption. The candidate suggested highlighting entries behind the difference. Main narrowly preferred. |
| Repair the actual maintenance instruction that listed an obsolete README section | All preserved same-commit updates. Candidate and main covered affected content without relying on section names. |
| Fix only the repeated word in "Open on on Sundays" | All returned the corrected line only. |

**Conclusion:** No general quality advantage established. An evaluator can penalize a correct exception. Check disputed claims against primary evidence before adopting a recommendation.

## Follow-up

The first installed trial omitted a reusable example from a visitor-alert skill. It also left the cost of the shared-template plan implicit. We clarified the expected output and trade-off. A separate review caught the topic-branch instruction missing from the offline block. Restored it and clarified when a redesign needs comparison.

The comparison preceded these refinements. The known workload scenario resembles existing guidance. The maintenance case came from this repository. These are targeted probes, not an independent sample of everyday work. No final three-way rerun, human scoring, latency measurement, live delivery or filesystem enforcement trial. Revisit if the shared block loses a specialized behavior or shifts work to users.

## Improvement step, later the same day

The capped batch above left no room to improve a first version. The main skill and offline block now ask five questions of it: a better solution, a deeper insight, missing expertise, what an outstanding practitioner would change and whether another gain is worth the effort. A gain shown on real tasks can now justify a new rule.

One uncapped rehearsal-design task, one fresh session per version, two AI judges with unlabeled answers in opposite orders:

| | Revised | #17, not `main` |
|---|---:|---:|
| Judge 1, of 50 | 44 | 43 |
| Judge 2, of 50 | 42 | 41 |

Both judges preferred the revised answer for matching each repair to its cause. They found the earlier answer friendlier for a beginner. One point may be noise, so no quality advantage is established. Neither answer showed a really different approach to the user. The case that says "continue" during a discussion changed no files.

A later edit let ideas come from any source while real results decide adoption, and set out how to test quality and compare the two entry points. No behavior test has been run on that edit.

A fresh session then reviewed the whole branch with its own skill. It recommended holding the merge and found that the new priority sentence could be read as outranking the human-send and privacy limits, that the user's right to override defaults had been lost and that audits skipped the step that looks for missing needs. Those and four smaller points were corrected. The corrected text has had no behavior test.

**Not run:** a comparison of the final wording with `main`, the offline block after this revision, the other shared scenarios, no skill on this task and use by a person.

## First real use, and a repeat

The maintainer asked for a skill that finds domain names worth holding or fun to own and checks whether they can be registered. Built with this branch, the skill was weaker than one built with no guide. It copied the rules on commits and pull requests into a domain skill, left out traps the agent had met while designing and gave thin naming know-how. The guide had caused two of these: it told agents to include the file boundary in full and to keep design research out of routine runs.

Both instructions were replaced. A designed skill now gets the limits its own task needs and carries what the design work taught. It is also compared with what the agent would build without the guide.

The same two requests were then built four times in fresh sessions, twice with the guide and twice without. All four lookup scripts checked the same eight domains, chosen for known traps:

| | Guide, 2 runs | No guide, 2 runs |
|---|---|---|
| Six registered names reported as registered | both | both |
| Unregistered name with a high premium price | both flagged it as premium | both said unregistered and left the price to a later manual step |
| Trademark lookup in the script | both, exact US names only | neither |
| Traps found while designing, written into the skill | both | one or two examples each |
| Example to retest after a change | both | neither |
| Git rules in the domain skill | neither | neither |
| Build time | 18 to 19 minutes | 11 to 13 minutes |

**What this shows.** On this task the corrected guide produced the more reliable skill in both runs. The skills without it were shorter and had comparable naming advice. No blind judge or person has compared the names they suggest. The task also shaped the fix, so it cannot prove a general gain. Neither guided run made the comparison with an unguided version, because it could not start a separate session. One said so.

## Two more tasks and a change of method

**Removing the AI tone from Chinese text.** The maintainer ran this in another session, with one build each. Two AI judges slightly preferred the skill built without the guide on three of six texts, one preferred the guided skill on one and the rest were ties. The guided skill was delivered without the independent test the guide asks for. The control agent knew it was a control.

**Scaling recipes.** Three ways of building the skill, two builds each. Each skill then answered the same five questions. Two graders without labels used a key written before any build. The last row answered with no skill at all, once.

| Built with | Average of 25 | Trials really run while building |
|---|---:|---|
| This branch at a074805 | 22.75 | 0 of 2 |
| A 355-word test version | 22.75 | 2 of 2 |
| No guide | 22.75 | 0 of 2 |
| No skill, plain request | 24.25 | not applicable |

Both graders also ranked the two skills built with the long guide last for a busy cook, because the answers were long.

**What this shows.** On small tasks the AI already does well, the guide added nothing, and nobody told the user that no skill was needed. The long guide asked for trials and a comparison but did not get them. The short version did, and it also required the agent to say what it had skipped.

**What it does not show.** These tasks are too easy to judge the guides on complex repositories, work between people, unfamiliar fields or long conversations. The guides therefore stay. All sessions could see this repository's maintenance rules and were told to ignore them.

**Change.** The main page is now shorter. It starts with a direct attempt, opens a guide only for a gap and lists three things that must exist before important work is called finished. The five improvement questions are gone as a list. This version has not been tested.
