# Reviewing an existing prompt, skill or repository

Goal: find what makes results worse or work slower, find what would make them better even where nothing is broken, and propose a redesign. With the user's permission the original design may be changed substantially, but explain why, and keep the preferences the user has explicitly asked for.

## What to look at

Apply ground rule 2 in SKILL.md. Pay particular attention to the reasons for past changes and the results people actually received. Support each finding with evidence as defined in step 3. Distinguish an observed gap from an untested suspicion.

For shared changes, check protected behavior and affected projects using [continuity.md](continuity.md). Apply the priorities in SKILL.md step 4 to findings and optional improvements. A recommendation to remove something is separate from permission to remove it.

If the existing checklist could miss a domain requirement or a simpler proven alternative, use [research.md](research.md). Test the current output against the evidence before proposing changes.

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

Use SKILL.md step 1 to distinguish a factual question from an audit. For an audit alone, give the step 4 readiness verdict, the main reason and all findings with evidence, effects and suggested fixes. Report coverage limits and stop.

For small edits as defined in Defaults, give the fixed version first and briefly explain what changed. For big reviews use the items below to prepare the plan and delivery. Keep details in the files when editing. Surface decisions and material risks unless the user requests the full review.

1. **One-sentence verdict**: the biggest problem right now.
2. **Problem table**: problem | evidence | effect | suggestion. Order by impact as in Defaults.
3. **Improvements**, only if any are worth the user's attention: changes worth making even though nothing is broken, such as a better structure, faster or cheaper runs, or what a well-made comparable project does (only ones you have checked). For each: the expected gain, the cost, and whether real use has shown the need; an improvement no one has needed yet is labelled as such. Describe each by what the user gets (better results, less work), not by how it works. How many: see Defaults.
4. **Redesign options**: recommend a "light fix" (fix the problems), and offer a "rebuild" (change the structure) only when the structure itself is the problem. Say which improvements each includes.
5. **The revised version**: follow the approval decision in SKILL.md step 2. When there are many changes, include a summary of what was removed, merged, moved and added.
6. **Evidence**: report the real-task checks from SKILL.md step 3, any gaps and what would change the verdict.

## Take care

- Keep preferences the user stated before (in records or the conversation). Ask before changing them.
- Before deleting a rule, check the records for why it was added. If that problem could still happen, keep the rule or find a better wording.
- Change only what needs changing; do not touch unrelated content along the way.
