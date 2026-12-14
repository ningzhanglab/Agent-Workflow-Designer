# Changelog

A concise, user-facing summary of **significant** changes. Follow the spirit of [Keep a Changelog](https://keepachangelog.com/); group related changes rather than recording every commit.

Exact file diffs live in Git history. Use [records/](records/README.md) only when substantial decisions, investigations, experiments, or verification evidence need separate documentation.

**Dates:** collect new entries under `## Unreleased`. When you publish a release or snapshot, rename that section to a dated heading, `## [version] - YYYY-MM-DD` (or `## YYYY-MM-DD` if the project has no version numbers), and start a fresh `## Unreleased` above it. Use ISO dates (YYYY-MM-DD), newest first.

**Authors:** do not name authors or agents in entries; link the PR instead, which records who made and reviewed the change. Thanking outside contributors is welcome. AI involvement belongs in the PR and, for substantial work, in the record's **AI assistance** line.

## Unreleased

### Added
- Coordinate related projects, protect existing uses during changes and prepare recovery plans and handoffs. Reviews now prioritize improvements and compare recurring work with earlier runs when evidence is available ([#6](https://github.com/ningzhanglab/Agent-Workflow-Designer/pull/6)).
- First version of the `agent-workflow-designer` skill: designs prompts, workflows, skills and repository frameworks for non-technical users, starting from just an idea or by reviewing something that exists. The AI reads everything first, asks at most one round of multiple-choice questions, recommends a plan with a reference when the user is unsure, and finishes with a structured final check that ends. Pushed directly to `main` at the maintainer's request (no pull request). See the [design record](records/2026-12-10-initial-skill-design.md).
- Four copy-and-paste prompts for use without installing the skill: improve a skill or repository, final check, start from an idea, and general purpose.
- README quick start: use the skill by copying a link, in a chat window or in Claude Code ([#1](https://github.com/ningzhanglab/Agent-Workflow-Designer/pull/1)).

### Changed
- A follow-up that changes the kind of task or the material it needs now starts again from step 1, so the AI re-reads and re-asks who the result is for. The copy-a-link prompt now treats a page that loads only as a summary as not loaded, and the README tells users how to bring a long chat back to the skill. Prompts 1, 3 and 4 are updated; the same-task comparison is not yet run.
- On a follow-up question, the AI reuses earlier reading only if it covered the material the new question needs, not just the same files at the same version. Fixes a case where a structure-only scan was taken as having read the contents. The skill, all four standalone prompts and the README are updated. Pushed directly to `main` at the maintainer's request (no pull request); the same-task comparison is not yet run.
- Plan shared changes by risk, preserve compatibility during migrations and report omissions with evidence. Follow-up reviews can reuse verified reading. Shortened all four standalone prompts. See the [comparison](records/2026-12-13-risk-and-review.md) and [pull request](https://github.com/ningzhanglab/Agent-Workflow-Designer/pulls?q=is%3Apr+head%3Afix%2Frisk-and-review).
- Final checks show evidence and leave files unchanged unless fixes are requested. Repeat checks revisit earlier findings. The skill and standalone prompts reuse approvals for the same scope and flag fixes they could not verify.
- The designer now considers downstream effects, upkeep and user effort before recommending changes. It checks important failure cases and reports whether to use, trial or hold the result. The four standalone prompts follow the same review process ([#5](https://github.com/ningzhanglab/Agent-Workflow-Designer/pull/5)).
- Audits and inspection-only checks leave files unchanged. Standalone prompts now cover one-off requests, approval checklists and bounded reviews. The skill template has valid YAML, workflow examples keep sending with a person, and the project now uses the MIT License ([#3](https://github.com/ningzhanglab/Agent-Workflow-Designer/pull/3)).
- A request for only a final check now goes straight to the structured final check, and the skill's description names that and other common requests ([#1](https://github.com/ningzhanglab/Agent-Workflow-Designer/pull/1)).
- The "improve a skill or repository" and "general purpose" prompts now include the acceptance checklist and the finite final check, matching the skill ([#1](https://github.com/ningzhanglab/Agent-Workflow-Designer/pull/1)).
- Small jobs are now built and checked before delivery (previously they skipped straight to delivery), and they get a shorter delivery: the result, how to use it and the next step. The "start from an idea" prompt now includes an acceptance checklist and a final check, and the prompts no longer use a generic "top expert" role ([#2](https://github.com/ningzhanglab/Agent-Workflow-Designer/pull/2)).
- Replies now open with the result. The AI does its checks quietly and adds only a line or two on what the user should look at. Plans and checklists are shown only for big jobs, before work starts, and a prompt or a single short file counts as a small job. In a blind comparison on three everyday tasks, this version beat the previous one on all three and using no skill on two ([record](records/2026-12-10-real-task-comparison.md)).
- Starting from an idea: the user approves a short plan in their own terms instead of a design table, sees 2 to 3 directions only when they really differ, and gets practice examples to test the result. In a blind re-test this brought the idea task level with using no skill ([record](records/2026-12-10-real-task-comparison.md)).
- The skill now proposes improvements beyond what was asked (a better design, or faster and cheaper runs), even when nothing is broken. A review lists them as their own section, each with what the user gains and what it costs, and only ones a non-technical user can use without technical skills ([#2](https://github.com/ningzhanglab/Agent-Workflow-Designer/pull/2)).
