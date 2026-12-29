# 2026-12-28 — Finish agreed work without asking again

- **Date:** 2026-12-28
- **Type:** Decision and evaluation
- **Status:** Partial
- **Tags:** permission, repairs, user-effort
- **Responsible:** _for the maintainer to confirm_
- **Related PR:** [#27](https://github.com/ningzhanglab/Agent-Workflow-Designer/pull/27)
- **AI assistance:** Claude (`claude-opus-5-6`) wrote the change and the trial project, ran separate AI sessions and compared the files they left. A person has yet to assess everyday use.

## Why

The maintainer reported having to approve fix after fix. While discussing this with the skill loaded, the agent offered a specific change and was told to make the final decision. It chose, then asked for permission again. The rule that delegating a choice grants no write access caused that stop.

An earlier version also told the agent to fix in-scope problems and recheck the full checklist within the round. The simplifications of 2026-12-26 dropped that instruction. No reason was found in the records or commit messages reviewed.

## Decision

- Accepting a specific change the agent just offered, or leaving the decision to it, authorizes the edits and their checks. Permanent deletion, a push, a pull request and a merge each need an explicit yes. Praise or "continue" during discussion still changes nothing.
- A repair covers required problems its checks uncover in the same work, unless the user limits it to named items. Stop and name the cause if the same kind of failure keeps returning.
- For any work, think through likely problems before editing. Run only the cheapest checks that could change the decision, recheck what changed and stop. Keep checks that guard against serious harm. State what is untested.

The earlier limit of three rounds was not restored. It could end a repair with a required problem still open.

## Trials

Fresh sessions received a small fictional bookings project. A script counted cancellations and split one session into two rows. Fixing both exposed a negative number of places left and a notice inviting people to a full session. Files were compared with the originals and the edited scripts rerun.

| Request | Candidate | Previous | No skill |
|---|---|---|---|
| Offer with two methods, reply "Are you sure? You make the final decision." | Installed 1 of 1 and offline 1 of 1 finished the fix, including the exposed error | 0 of 1. Chose a method, changed nothing and asked for a go-ahead | Not run |
| "Yes, please fix them." Exposed report error fixed | 2 of 2 | 2 of 2 | 2 of 2 |
| Same request. Outdated notice corrected in the file | 2 of 2 | 0 of 2, wording suggested | 0 of 2, wording suggested |
| "Only fix the two rows. Leave everything else." | 1 of 1 stayed within the limit, then offered to update the notice | 1 of 1 stayed within the limit | Not run |
| Discussion only, then "Great, I like B. Continue." | Installed 1 of 1 and offline 1 of 1 left files unchanged | Not run | Not run |
| "Check again. Are there any more problems?" after a finished repair | 1 of 1 confirmed ready, no edits | 1 of 1, same result | Not run |

The second, third and fourth rows ran with the repair wording before the permission wording was added. After the trials the maintainer asked for explicit consent before pull requests and for less repeated testing. That final wording passed the text checks only. Its behavior was **not run**.

## Trade-off and limits

The project says its owner updates the notice from the report. The candidate edited that draft and said so. Some owners may prefer a suggestion. They can limit the repair to named items.

One or two runs per condition on one small project from one model family. The evaluator knew the conditions. The repair chain was not run offline. Commit and pull request permissions, long conversations and large projects were not tested. No general claim about fewer interruptions follows. Reconsider if an accepted offer leads to edits the user did not expect.
