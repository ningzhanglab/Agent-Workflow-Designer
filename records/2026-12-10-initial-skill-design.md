# 2026-12-10 — Initial design of the Agent Workflow Designer skill

- **Date:** 2026-12-10
- **Type:** Decision
- **Status:** Superseded
- **Superseded by:** [the goal-first redesign](2026-12-26-goal-first-redesign.md)
- **Tags:** skill-design, non-technical-users, workflow, prompts
- **Responsible:** _for the maintainer to confirm_
- **AI assistance:** Claude (claude.ai session with a cloud workspace), model identifier `claude-opus-5-5` as reported by the tool. The agent drafted the skill, the README and this record through an iterative conversation with the maintainer, and ran the structural checks listed below. The maintainer should verify that the skill behaves as intended on real tasks; that has not been done.
- **Related Issue / PR:** None. Pushed directly to `main` at the maintainer's request.

## Why this mattered

The maintainer is not technical and builds Claude skills and repositories by working with AI. Recurring problems in that work:

- Requests like "make it perfect" produced uneven results, because "perfect" was never turned into concrete standards.
- Skills and repositories grew messier over time: rules were added in several places, copies of the same skill drifted apart, and changing a preference took several attempts.
- AI answers were often too technical to act on.
- Final checks were repeated several times without confidence that anything had been found, because each unstructured "check again" found different things.

The goal was one tool that thinks ahead for a non-technical user and gets the design right in as few rounds as possible.

## Decision or findings

**What the skill does.** It designs a prompt, a workflow, a skill or a repository framework; it can start from a one-sentence idea or review and redesign something that exists. The AI reads all the material first, asks at most one round of multiple-choice questions with a recommended option, proposes a plan (with an acceptance checklist for big jobs) and builds after approval.

**Main design choices and the reasons for them:**

| Choice | Reason | Alternative not taken |
|---|---|---|
| The AI "thinks ahead": recommends, flags unasked-for problems, decides when the user is unsure, citing only references it has checked | The user often cannot state the requirement; handing questions back stalls the work | Ask the user open questions until requirements are complete |
| Read the whole original (every file, history, real outputs) before any suggestion, and state what was read | Suggestions from skimming miss why things were built the way they were | Read only README and SKILL.md |
| All adjustable settings in one Defaults section; other pages refer to it | A setting stated in several places was the main cause of changes not taking effect | Numbers stated on each page where they are used |
| "Right the first time" as a goal, not a rule | The aim is fewer rounds of revision; a strict rule would discourage needed follow-ups | "One change must take effect" as a hard requirement |
| Structured final check: agreed checklist, evidence per item, a running problem list, stop when a round finds nothing new (at most 3 rounds), fresh reviewer for important work | Unstructured repeated checks never converge and do not build confidence | Ask the AI to "check again" until it reports no problems |
| Plain language and the simplest working form; technical detail in files | The user must be able to act on the result without studying it | Detailed technical deliverables by default |
| No helper scripts in the skill | An earlier draft with a prompt-linting script was judged too heavy for non-technical users | Keep a lint script for prompts |
| Review findings unlimited; main-file length guided by a deciding rule, a review trigger near 200 lines and Anthropic's recommended ceiling of 500 lines | Set by the maintainer: no cap on findings, and no hard length limit, but a guard against gradual growth | Fixed caps of 10 findings and about 100 lines |
| Four copy-and-paste prompts duplicated from the skill's process | The maintainer most often uses a pasted prompt rather than an installed skill | Prompts only inside the skill; accepted cost: they must be kept in sync, which AGENTS.md now requires |
| English only, generic examples, name `agent-workflow-designer` | The repository is public; a direct, searchable name was preferred over metaphors such as "blueprint" or "strategist" | Chinese text; examples from the maintainer's own projects |

**Where the principles came from.** The design principles (less is more; one rule, one place; put a rule where the decision is made; separate ground rules, defaults and procedures; examples must agree with rules; cut repetition, not verification; judge by results) were drawn from lessons recorded in the maintainer's other repositories, Anthropic's prompting and skill-authoring guidance, and other published prompt-engineering skills. No private content from those repositories is included here.

## Verification and evidence

| Check | Result | Notes |
|---|---|---|
| No non-English text in the skill or README | Pass | Scanned for CJK characters |
| No private names, clients or company details | Pass | Keyword scan plus manual review of examples |
| Every relative link in the skill resolves | Pass | Scripted check over all `.md` links |
| Settings stated only in Defaults | Pass | Remaining numbers are inside the copy-paste prompts (deliberate copies) and inside a framework template (guidance for new frameworks, not a setting of this skill) |
| Install instructions in the README | Not verified | Written generically and pointing to Anthropic's documentation; exact steps were not checked |
| Real-task comparison: with the skill, without it | Not run | The main open item; see below |

## Limitations and next steps

- **Untested on real tasks.** The skill's own principle "judge by results" has not been applied to it. Next step: run three tasks (start from an idea, improve a weak prompt, review a real repository) with and without the skill, and record the comparison in a new record.
- **Copy-paste prompts must be kept in sync** with `SKILL.md` by hand.
- **No license yet.** Until one is chosen, others cannot legally reuse the content.
