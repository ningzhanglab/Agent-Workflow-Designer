# Reviewing an existing prompt, skill or repository

Goal: find what makes results worse or work slower, find what would make them better even where nothing is broken, and propose a redesign. With the user's permission the original design may be changed substantially, but explain why, and keep the preferences the user has explicitly asked for.

## What to look at

Read all of it first, as ground rule 2 in SKILL.md requires. In a review, two parts matter most because rules alone do not show them: the change history, which says what went wrong before and why each rule was added, and real outputs, where most problems actually appear. Every finding in the problem table must quote the place it comes from; a finding you cannot point to in the material does not go in.

For shared changes, check protected behavior and affected projects using [continuity.md](continuity.md). Apply the priorities in SKILL.md step 4 to findings and optional improvements. A recommendation to remove something is separate from permission to remove it.

## Review checklist

| Problem | How to spot it |
|---|---|
| Repetition | The same point appears in two or more places |
| Contradiction | Two requirements cannot both be met; an example disagrees with a rule |
| Too long | The main file holds content only a few cases need; sentences that could go without changing results |
| Rules without a reason | No one can say what problem the rule prevents |
| Misplaced rules | A rule every request needs is buried in a sub-page or a long paragraph; a rarely used rule sits in the main file |
| Preferences written as rules | Language, length or format choices written as hard requirements |
| Forceful tone | Many "MUST"s, "NEVER"s or all caps, leading to over-application |
| Unclear responsibility | Two skills both handle the same request, or a kind of request is handled by none |
| No checkpoints or stopping point | A big job runs straight through, or no one knows when it is done |
| Growing longer | Records show rules keep being added without results improving |
| Repeated work | Run logs show the same instructions or material read again and again, the same source opened several times, an export after every item |
| Multiple copies | The same skill or material exists in two repositories or folders, and the copies already differ |
| Overlapping repositories | Two repositories maintain the same kind of information, and it is unclear which one is right |
| Outdated | Links, tools or facts have changed |

## What to deliver

For an audit alone, give the verdict and findings from items 1 and 2 below, even for a single file. Apply the readiness criteria in SKILL.md step 4 to the reviewed work. Report coverage limits and stop.

When edits are requested, a small review (a prompt or one short file; see Defaults) is a small job: open with the fixed version, then a short plain list of what was wrong and what you changed. For big reviews use the items below to prepare the plan and delivery in SKILL.md. Keep detailed findings in the files when editing. Show the user only decisions and material risks unless they request the full review.

1. **One-sentence verdict**: the biggest problem right now.
2. **Problem table**: problem | where (quote the original) | effect | suggestion. Ordered by impact; how many to list: see Defaults.
3. **Improvements**, only if any are worth the user's attention: changes worth making even though nothing is broken, such as a better structure, faster or cheaper runs, or what a well-made comparable project does (only ones you have checked). For each: the expected gain, the cost, and whether real use has shown the need; an improvement no one has needed yet is labelled as such. Describe each by what the user gets (better results, less work), not by how it works. How many: see Defaults.
4. **Redesign options**: recommend a "light fix" (fix the problems), and offer a "rebuild" (change the structure) only when the structure itself is the problem. Say which improvements each includes.
5. **The revised version**: follow the approval decision in SKILL.md step 2. When there are many changes, include a summary of what was removed, merged, moved and added.
6. **Evidence**: report the real-task checks from SKILL.md step 3, any gaps and what would change the verdict.

## Take care

- Keep preferences the user stated before (in records or the conversation). Ask before changing them.
- Before deleting a rule, check the records for why it was added. If that problem could still happen, keep the rule or find a better wording.
- Change only what needs changing; do not touch unrelated content along the way.
