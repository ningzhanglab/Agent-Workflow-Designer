# Reviewing an existing prompt, skill or repository

Goal: find what makes results worse or work slower, find what would make them better even where nothing is broken, and propose a redesign. With the user's permission the original design may be changed substantially, but explain why, and keep the preferences the user has explicitly asked for.

## What to look at

Apply ground rule 2 in SKILL.md. Before recommending a substantial change, compare it with keeping the current result. Check relevant decisions and actual outputs, especially before restoring something deliberately removed. What changed since that decision? Preserve the user's intent even when the method changes. If history is missing, say what remains uncertain. Distinguish observed failures, demonstrated opportunities and ideas still worth testing. A review can end with no changes.

For shared changes, check protected behavior and affected projects using [continuity.md](continuity.md). Apply the priorities in SKILL.md step 4 to findings and optional improvements. A recommendation to remove something is separate from permission to remove it.

If the existing checklist could miss a domain requirement or a simpler proven alternative, use [research.md](research.md). Test the current output against the evidence before proposing changes.

## Learn from examples and feedback

Use only the part that fits. Keep discussion in chat under SKILL.md ground rule 4.

### Learn from examples

Compare what the user likes and dislikes for the same purpose. Identify the feature, its effect on the reader and exceptions. Treat a shared detail as a hypothesis until it explains a preference or meets a requirement. With one example, keep the inference tentative. Turn the useful pattern into a check and try it on different content without copying distinctive wording or carrying over incidental facts.

For example, two good updates might both lead with an action and include a date. Try an update with no deadline. Can the reader still see what to do without an invented date?

### Make vague reactions actionable

Inspect the actual result in its intended setting when available. Preserve what works and anything the user wants kept. Point to a specific detail, explain its likely effect and offer a small before-and-after example. If different interpretations would lead to different choices, show a short contrast or ask a focused question. If the result is missing, say what would help distinguish causes. A reaction to one output alone does not establish a lasting preference.

### Trace an inconsistent result

Compare a failure with a working case under comparable conditions. Follow the input through the instructions, intermediate output, tools and final delivery. Find the first observable mismatch. Consider missing input, conflicting rules, skipped steps, model or tool limits and the check itself. Separate evidence from possible causes. If runs vary, repeat safely where possible before drawing a conclusion.

Recommend the smallest change at the responsible step. A single unexplained miss gives little reason to add a permanent rule. After an authorized fix, replay the failure and a case that must keep working through the normal entry point. Inspect what the recipient gets and mark any untested part.

## Test the criteria

For important or recurring work, try both directions against the intended outcome.

- Could a poor result pass? A notice can include a date and a place but send readers to a canceled event.
- Could a good alternative fail? Requiring the date in every heading can rule out a clear notice that shows it once, prominently.

Use the evidence to refine proposed checks. Keep agreed requirements visible and report conflicts separately. Never relax a requirement to pass a draft. If a check changes, explain why and apply it to each option, including the original.

## Look beyond a passing checklist

Choose a check that could change the decision. For writing, identify the specific insight a reader gains and check the evidence and voice. For visuals, inspect what someone notices first at the intended size. For research, try to disprove the decisive claim. For engineering, run the affected path with a nearby failure and a working input.

For example, if a missing field breaks an import, try a field of the wrong type too. Keep valid records working. If the result is already strong, preserve it.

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
4. **Redesign options**: compare a focused change with a redesign when a different structure could materially improve the result. Recommend the simplest option supported by evidence. Say which improvements each includes.
5. **The revised version**: follow the approval decision in SKILL.md step 2. When there are many changes, include a summary of what was removed, merged, moved and added.
6. **Evidence**: report the real-task checks from SKILL.md step 3, any gaps and what would change the verdict.

## Take care

- Keep preferences the user stated before (in records or the conversation). Ask before changing them.
- Before dropping a safeguard, show how the original failure stays covered.
- Change only what needs changing; do not touch unrelated content along the way.
