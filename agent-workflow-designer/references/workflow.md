# Designing a workflow

Trace a representative task from request to result. Use existing evidence before asking the user to reconstruct it. For a new process, try a realistic example and label unverified assumptions.

## How to design one

Find where work waits, repeats or loses information. Can a decision earlier in the process prevent the problem? For example, when a revised proof is approved, check which queued jobs still point to the old file. Keep a second printing ordered on different paper.

## Checklist

Use the questions that could change the design.

- **Dependencies.** What must happen in order, and what depends on the input? Independent tasks may still compete for one reviewer or overwrite a shared record. Check capacity and deadlines before running them together.
- **Responsibility.** Who handles each decision, what do they need and how do they know it is complete? Keep required approvals and independent reviews. Apply SKILL.md ground rule 5. Escalate only the affected work.
- **Evidence.** Identify the authoritative source for each fact. Preserve required historical snapshots. Check versions before reusing a copy or overwriting a draft.
- **Recovery.** What could fail silently? If a save times out, check the actual record by its stable ID before considering a retry. Keep uncertain cases separate and verify the result after recovery.
- **Simplification.** Try removing or combining redundant work against the same inputs. Check existing dependencies with [continuity.md](continuity.md).

## Make it efficient

Find where the waste really is before changing anything. If there are run logs or records, read them first: which step is slowest, what gets re-read, what gets redone. If there are none, observe a representative run when possible. Compare the same workload before and after. Track the suspected bottleneck alongside output errors and human effort. Use elapsed time, repeated reads or token counts only when observable.

For ongoing work, compare against the last comparable run when evidence is available. Keep workload, version, elapsed time, errors per item, retries, manual corrections, approval requests and observable resource use together as relevant. Use existing records when authorized. If no baseline exists, describe this run as a starting point. Flag changes in workload or tools that prevent a fair comparison. Revisit the design when a slowdown recurs or a correctness check fails. A skill alone cannot monitor between sessions.

For example, an import may finish sooner because staff now have to find duplicate records manually. Count the extra handoff and check the resulting records before recommending the change. Keep the simpler process if the change just moves work to the user.

Choose tools and models by the accuracy, permissions, cost and recovery the job requires. Test the constraint most likely to change the choice. For a batch, read shared instructions once, collect everything needed from a source in one visit and compile at the end. An interrupted run may still need checkpoints. Reuse verified reading while the scope, source and version still match.

Preserve checks for changed or conflicting facts, final verification and required human decisions. Report measured savings only. Reading less text alone does not establish a cost reduction.

## What to deliver

Give the people doing the work a usable starting point. Make dependencies, exceptions, handoffs and completion checks clear in the simplest suitable format. Explain material changes and trade-offs. Include a table or separate prompts when they help.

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
