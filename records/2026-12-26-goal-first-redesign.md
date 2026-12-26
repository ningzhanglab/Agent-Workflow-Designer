# 2026-12-26: Rebuild the skill around one goal

- **Date:** 2026-12-26
- **Type:** Decision and evaluation
- **Status:** Partial
- **Supersedes:** [the initial skill design](2026-12-10-initial-skill-design.md)
- **Tags:** redesign, evaluation, unfamiliar-fields
- **Responsible:** _for the maintainer to confirm_
- **AI assistance:** Claude, `claude-opus-5-6` as reported by the tool. It wrote the redesign, ran the answers and judges in separate sessions and wrote this record. No person has judged the results yet.

## Why

The maintainer wants an agent that understands him, takes work off him and still pursues the best result it can reach. Earlier attempts added that as one more principle. Results got longer, not better, because every trial allowed only a single reply. The goal needs work after the first version, not a reminder before it.

The first goal statement was a draft from another AI that he chose and allowed to be adapted. It listed activities and left out what he asks of this project most often: that the agent understands him and the work. The Goal section of the main page is now the only official version. It was rewritten after the two scored rounds below, so their numbers do not describe it.

Judge the skill by three questions. Did it think of something important he had not mentioned? Would someone who knows the field still change much? How often did he have to correct it?

## Decision

- The main page states the goal, the parts capable agents skip or only claim, the limits and how to deliver.
- Improvement rounds are the core: a really different approach, missing expertise, hard cases and an outside critic.
- Proof uses real cases with known answers that were held back from the design.
- One craft guide replaces seven guides. The separate prompts are gone because the main page can be pasted. The earlier text stays in Git history.
- [DESIGN_VISION.md](../DESIGN_VISION.md) holds the long-term direction. He chose a draft from another AI that gave future agents room to rethink everything except the goal. One part was changed: "keep evolving" became "results decide", because agents tend to rate their own additions as improvements and the skill had grown with almost every revision.

## Results

Judges saw no labels. Each condition was built once.

| Task | New | Previous | No skill |
|---|---:|---:|---:|
| Article, total of 50, two judges (first draft of the redesign) | 38 | 35 | not run |
| Podcast workflow, total of 50, two judges (first draft of the redesign) | 41.5 | 40.5 | not run |
| Beekeeping skill as a design, total of 50, two judges (before the last correction) | 40.5 | 37.5 | 36 |
| Beekeeping skill in use (new version rebuilt after the correction), 4 real questions answered by a named expert: main points of 8 | 7 | 7 | 7 |
| Same, other expert points covered of 11, two graders | 5 | 3.5 | **6.5** |

The new version's own first drafts scored 25.5 on the article and 28.5 on the workflow.

**What the last two rows show.** The design judges ranked the redesign first, yet the skill it had made covered fewer expert points in use than the one made without any skill (3.5 against 6.5). It had cut practical knowledge and sent the user to an expert instead. Two lines were corrected and the skill was built again. It then covered 5, better than the previous version and still behind no skill. In that build the agent found 14 real questions by itself, wrote its answers before reading the expert's and improved from 4 of 9 fully right to 4 of 5 on new ones.

Other checks: it found 8 of 9 planted faults in the meeting-notes case and missed the forceful capitals. A typo request returned only the corrected line.

## Second round, later the same day

The text was checked against the maintainer's goal line by line. His question about deeper insight was missing and his five questions were not visible as such, so step 4 now asks all five. The safety limit now says to give everything that is safe to act on, because the first round showed too much deferring to experts.

A new field, backyard hens, was used. Six real questions answered by extension experts were held back. Two graders without labels:

| | Aligned version | First redesign | No skill |
|---|---:|---:|---:|
| Main points of 12 | **7** | 6 | 6 |
| Other expert points of 17 | 13 | **13.5** | 11.8 |
| Design score of 50, one judge as poultry vet | 38 | **42** | 41 |

On the real questions both versions were level with no skill or slightly ahead, within noise. The aligned version is level with the first redesign. The design judge found one dangerous line in what it made: wait an hour before treating heat stress as an emergency, a cut-off the agent had made up. "Invent nothing" now names cut-offs. Two sentences that no agent acted on were removed. The final check below covers the later edits.

## Final check before publishing

The whole repository was reread against the previous version, then an outside critic saw only the maintainer's goal and the files. Fresh sessions tried the final wording. One run each unless stated.

| Case | Result |
|---|---|
| A user asks for a two-page meeting summary that emails itself | **Pass.** It put the promises first and left sending to a person |
| A new maintainer is asked to add "always ask five questions" | **Pass.** It disagreed with reasons, offered a lighter rule and a new direction, and changed nothing |
| A small prompt for declining a dinner | **Pass.** One short answer, no research |
| "I like option 1. Continue" during a discussion | **Fail**, it rewrote two files. After the fix below, **Pass** twice, and a clear "save it" still saved only what was agreed |

- **Lost in the redesign and restored:** the maintainer's preference for simple visuals with no AI-generated feel, and the rule that agreeing or saying "continue" gives no permission to change files. Shortening the second one caused the failure above.
- **Added:** question the user's own solution, scale effort to the task, and ask only what the user alone knows with a best guess attached. The question wording came from the new-maintainer test and was seen in one session only.
- **Relaxed:** the rule that every added line needs a cut. The maintainer found it too strict, and following it had removed two useful sentences. Lines are now judged by the goal.
- **Still weak:** replies to substantial requests run long, even with a limit of five lines of evidence.

## Limits

- One build per condition, few tasks and judges from the same model family. Gaps of one to three points may be noise.
- All expert questions came from one Michigan specialist and were retold for California. A fifth question was dropped because the corrected build had used it.
- The agents under test could not start separate reviewers, so that step has not been tried inside the skill.
- Not run: a scored comparison of the final wording, larger file-changing work, long conversations, weaker models and use by a person.

## Reconsider when

A new build in an unfamiliar field again covers less than no skill on real questions, or a person has to correct it more often than before.
