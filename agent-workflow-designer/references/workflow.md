# Designing a workflow

A workflow breaks a recurring job into fixed steps: what each step does, what it hands over, and who approves it. With a good workflow, people and AI follow the same order every time, so nothing gets messy or missed.

## How to design one

1. **Write down how it is done today.** Have the user describe it, or reconstruct it from existing files and chats. For a new idea, label the proposed steps as a first draft and test them against an example.
2. **Find the pain points.** Which step takes longest? Where do errors and rework happen? Which steps are done twice? Where does work wait for a person?
3. **Rearrange the steps** using the checklist below.
4. **For each step, state:**

| Step | What it does | What it needs | What it hands over | Done when | Who approves |
|---|---|---|---|---|---|

5. **Mark what the AI does and what people do.** Apply the human handoffs in SKILL.md step 3.

## Checklist

- **Can it go?** Identify redundant steps. Use the checks in [continuity.md](continuity.md) before removing or combining work.
- **Can steps merge?** Consider combining steps that use the same material and person. Preserve independent reviews and required approvals.
- **Can steps run at once?** Steps that do not depend on each other happen together, not in a queue.
- **Are checkpoints in the right places?** Pause for a person only where a mistake is expensive, such as before the direction is set or before anything goes out. Too many checkpoints slow everything; too few cause big rework later.
- **Direction before detail.** First hand over a cheap version (an outline, the text, a sketch); do the expensive part (layout, images, code) after approval.
- **One home for each piece of information.** For example, client details live in one file and every step reads from there; no step keeps its own copy.
- **Is there a way out?** What happens when a step gets stuck? How many retries? When does work go back a step?
- **Is there a final check?** Before the last step, check against the definition of done. Use a tool for anything a tool can check, such as word counts, formats and links.

## Make it efficient

Find where the waste really is before changing anything. If there are run logs or records, read them first: which step is slowest, what gets re-read, what gets redone. If there are none, observe a representative run when possible. Compare the same workload before and after. Track the suspected bottleneck alongside output errors and human effort. Use elapsed time, repeated reads or token counts only when observable.

For ongoing work, compare against the last comparable run when evidence is available. Keep workload, version, elapsed time, errors per item, retries, manual corrections, approval requests and observable resource use together as relevant. Use existing records when authorized. If no baseline exists, describe this run as a starting point. Flag changes in workload or tools that prevent a fair comparison. Revisit the design when a slowdown recurs or a correctness check fails. A skill alone cannot monitor between sessions.

For example, a weekly report may finish sooner because a reviewer now has to reconcile two totals manually. Count that extra handoff and check the final totals before recommending the change. Keep the simpler process if the change just moves work to the user.

Common savings:

- **Read the instructions once.** When processing many items (20 products, 10 articles), read the instructions and rules once at the start, not again for every item. Each item reads only its own material.
- **Reuse before redoing.** Use earlier results, but first check they are about the same thing, the same time period and the same conditions. Reuse only on a match; otherwise redo.
- **Screen cheaply, then go deep.** Round one uses cheap means (existing material, local data, no web) to build a shortlist for a person to choose from; round two does the expensive checking only for the chosen items.
- **Finish a source in one visit.** When opening a source, record everything needed from it at once instead of coming back to it.
- **Short output, complete records.** Summarize in chat. Save details to files only when the user has authorized that work.
- **Compile at the end.** Exports and summary tables happen once after the whole batch, not after every item.
- **Match effort to difficulty.** Steps that need judgment (research, review) go to a stronger model or higher reasoning effort; steps that follow an approved plan (filling in, executing) can use a lighter one; only real problems get escalated.
- **Chase only what matters.** Note small differences that do not change the conclusion, then move on.

What must not be cut to save effort: checking new or conflicting facts, the final check, and human checkpoints. When reporting savings, report only what was measured ("we read 90% less text"), not an extrapolation ("so it costs 90% less").

## What to deliver

1. The step table (format above)
2. A simple flow (optional, plain arrows are fine, e.g. collect → agree direction → produce → check → deliver)
3. Compared with before: what was removed, merged or given a new checkpoint, with one sentence of reason each
4. A ready-to-use prompt for each step, if the user needs it

## Example: from "always a mess" to a two-round workflow

**Before:** Each social media post went straight from raw material to a finished, designed graphic. The user then edited the text, and the design had to be redone.

**After:**

| Step | What it does | What it needs | Hands over | Done when | Approves |
|---|---|---|---|---|---|
| 1 Understand | Read the material, check the facts | Source material | Fact list with sources | Every fact has a source | — |
| 2 Text draft | Text only, no design | Verified facts | Draft for approval | Complete, nothing invented | User |
| 3 Produce | Design from the approved text | Approved draft | Finished post | Matches the approved text | — |
| 4 Check | Check against the standards | Finished post and standards | Check results | All checks pass | User takes a final look |

Why: text changes are cheap and design changes are expensive. Settling the text first avoids redoing the design.
