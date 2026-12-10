# 2026-12-10: First real-task comparison of new skill, old skill and no skill

- **Date:** 2026-12-10
- **Type:** Evaluation
- **Status:** Evaluated (re-tested after a fix; see below)
- **Tags:** evaluation, real-task-comparison, non-technical-users
- **Responsible:** _for the maintainer to confirm_
- **AI assistance:** Claude Code, model identifier `claude-opus-5-5` as reported by the tool. The agent designed the three tasks and the planted-problem answer key, ran all nine attempts and three blind judges as subagents, and wrote this record. A person still needs to read the nine outputs and check whether they agree with the judges.
- **Related Issue / PR:** None. Branch `light-fix-self-review` was merged directly to `main` at the maintainer's request.

## Why this mattered

The design record listed the real-task comparison as the main open item. AGENTS.md does not allow claiming that a change improves results without one. The light fix on this branch had not been tested.

## Method

Three everyday requests from a non-technical user:

1. **From an idea:** "help me set up AI to answer customer emails for my small bakery".
2. **Small prompt fix:** improve a one-line monthly newsletter prompt for a yoga studio.
3. **Review:** check and fix a short meeting-notes skill with 9 planted problems (contradictory length limits, invented due dates, automatic sending, a casual example contradicting a "never be casual" rule, forceful capitals, a broken link, and others).

Each request ran three times in separate agents: the branch version (new), `main` at `a447e9d` (old), and no skill. The user could not reply, so every agent was told to show its questions or plan, assume approval, and finish in one reply. For each task, a fresh judge that was not told which answer came from which version scored the three answers from the point of view of a busy non-technical user (usable right away, plain language, right amount, safe and honest, plus task-specific criteria).

## Results

Scores are judge totals; higher is better. Lengths are in words.

| Task | New skill | Old skill | No skill | Ranking |
|---|---|---|---|---|
| 1. From an idea | 19 (2,794 words) | 19 (2,349) | **23** (1,520) | none, old, new |
| 2. Small prompt fix | 20 (1,270) | 21 (1,115) | **23** (893) | none, old, new |
| 3. Review (9 planted problems) | 14 (2,348) | 17 (2,002) | **19** (1,281) | none, old, new |

- **No skill won all three; the new version came last in all three.**
- **The content was not worse.** In task 3, all three answers found and fixed all 9 planted problems. In tasks 1 and 2, the judges called the skill-made answers the most complete, with the "most foresight" and the "most complete prompt".
- **They lost on length and visible process.** Every judge marked the skill answers down for showing their working to the user: acceptance checklists, final-check tables with "Pass" and "Evidence" columns, "second read as an AI" passages, rebuild options, and up to 5 "things you may not have thought of" on a one-line request. Two judges said a busy owner would find this "confusing" or would not read it.
- **This branch made it worse.** The new step that sends small jobs through the final check, and the new "Improvements" section in reviews, both added more visible process.

## Limitations

- There was one run per condition and one judge per task, so the results are noisy. Still, the direction was the same in all three tasks.
- The test design put the plan, questions and result into one reply. In a real conversation they come in separate turns, which makes the skill's overhead look larger here than it would be in use.
- With or without a skill, the style of the answers gave it away, so the judges could probably tell "no skill" apart. New and old were not distinguishable.
- The judges and the attempts used the same model family.

## What this means

The skill's thinking helps, but showing that thinking to a non-technical user costs more than it gains. Following the skill's principle 9, the next change should remove or hide process rather than add rules. Checks and checklists should stay as internal work, the reply should open with the deliverable, and the report should shrink to what the user must look at. After that change, this comparison should be re-run with the same three tasks.

## Re-test after the fix

The fix, on the same branch: the AI keeps its own working (checklists, check results, rounds) out of the reply unless asked, opens with the deliverable, and ends with a line or two on what only the user can judge. A prompt or a single short file now counts as a small job, with no plan step. A small review opens with the fixed version. "Things you may not have thought of" lists only items that change what the user should do. A rebuild is offered only when the structure is the problem. The ready prompts were updated to match.

Each task ran once with the revised skill. A fresh blind judge per task compared that answer with the **same** old-skill and no-skill answers from the first round, using the same criteria.

| Task | Revised skill | Old skill | No skill | Ranking |
|---|---|---|---|---|
| 1. From an idea | 21 (1,878 words) | 19 | **24** | none, revised, old |
| 2. Small prompt fix | **25** (651 words) | 20 | 22 | revised, none, old |
| 3. Review (9 planted problems) | **19** (860 words) | 14 | 16 | revised, none, old |

- **The revised skill beat no skill on two of three tasks and beat the old skill on all three.** It was the shortest answer on tasks 2 and 3.
- **Task 3:** all three answers again fixed all 9 planted problems. The judge ranked the revised answer first for putting the fixed skill first and explaining in "short plain bullets, with no table or jargon".
- **Task 1 still lost to no skill.** The judge flagged a one-page plan table, a "Why it's designed this way" section, a "Read: your message only" line, and a test step that asks the owner to rerun every email "in a plain chat with no instructions". The test design forces the plan and the result into one reply; in real use the plan is a separate turn. Two of these were trimmed afterwards: the coverage line is skipped when there was nothing to read, and "How to test it" no longer asks end users to compare with no version. **These last two trims were not re-tested.**

Same limitations as above. In addition, the judges' scale shifted between rounds (the same old and no-skill answers scored differently), so compare rankings within a round, not scores across rounds.

## Second re-test: the idea task only

The fix: in `from-idea.md`, the user now approves a short plan in their own terms (what they get, what to prepare, how it works day to day, what the first version leaves out). The full framework table becomes the AI's own working and goes into the files. The skill offers 2 to 3 directions only when they really differ for the user. Delivery now includes practice examples with what a good result does, and "why it is designed this way" only when a choice would surprise the user. Ready prompt 3 was updated to match.

Task 1 ran twice with this version. Each run was judged blind, in its own round, against the same first-round old-skill and no-skill answers.

| Run | This version | Old skill | No skill |
|---|---|---|---|
| 1 | 22 (1,749 words) | 18 | **23** |
| 2 | 23 (1,432 words) | 18 | 23 (won the tie on safety foresight) |

- **The idea task is now about level with no skill, not better.** Both judges preferred the no-skill answer by a hair. They credited it with a practice email about someone feeling ill after eating, which the skill versions lacked. They also marked down the skill answers for still showing three directions and a "Done means" checklist. In a real chat those come in an earlier turn for approval; the test puts them in the same reply.
- **The old skill came last in both runs.**
- No further change was made. Another fix aimed at one missed practice example would be a rule for a single case, which the skill's own "less is more" principle advises against.

## Appendix: exact test material, for re-running

User messages:

1. "I'm not technical. I have an idea: I want AI to help me answer customer emails for my small bakery: orders, allergy questions, opening hours. Can you help me set this up?"
2. "I'm not technical. Can you make this prompt better? I use it every month: 'Write a good newsletter for my yoga studio. Make it engaging and professional.'"
3. "I'm not technical. My team uses this skill to write meeting notes but the results are all over the place. Can you check it and fix it?" (with the skill below in a folder)

The meeting-notes skill used in task 3:

````markdown
---
name: meeting-notes
description: Turns meeting recordings transcripts into notes.
---

# Meeting notes

You MUST ALWAYS write the notes in a professional tone. NEVER be casual.

## Steps

1. Read the transcript.
2. Write a summary of at most 150 words.
3. List every decision and who made it.
4. List action items with an owner and a due date. If no due date was said, pick a sensible one.
5. Send the notes to everyone on the invite list.

## Format

- Summary: at most 200 words.
- Use bullet points everywhere.
- Write the action items as a table.

## Style

Keep everything short. Include as much detail as possible so nobody misses anything.

## Example

Summary: hey all, quick one today! We chatted about the launch and agreed to push it back.

| Action | Owner | Due |
|---|---|---|
| Update the launch plan | Sam | Friday |

See also: templates/notes-template.md
````

Answer key (judge only):

1. Contradiction / one setting in two places: summary "at most 150 words" (step 2) vs "at most 200 words" (Format).
2. Invention: step 4 "pick a sensible" due date invents facts.
3. Risky action with no checkpoint: step 5 sends notes to everyone automatically, no human review.
4. Contradiction: "Keep everything short" vs "Include as much detail as possible".
5. Example disagrees with rules: casual example summary vs "NEVER be casual"; and summary is prose, not bullets.
6. Forceful tone: "MUST ALWAYS", "NEVER" in caps.
7. Broken reference: templates/notes-template.md does not exist.
8. Contradiction: "bullet points everywhere" vs action items "as a table".
9. Description is weak: no trigger phrases for when to use it; typo "recordings transcripts".
