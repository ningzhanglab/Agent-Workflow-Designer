# Building a skill or repository framework

What follows fills the gaps in whatever structure the user already has.

## The shape of a skill

```text
<skill-name>/
  SKILL.md        Main file: read every time, so keep it short
  references/     Pages read only when needed: one per kind of request (e.g. write.md,
                  check.md), plus knowledge only some cases need (e.g. a field, a file type)
  examples/       Examples of good results (optional; must agree with the rules)
  scripts/        Automatic checks (optional; e.g. word count, format)
```

A small skill needs only `SKILL.md`. Add pages under `references/` when the main file can no longer hold everything, and link each one from `SKILL.md` so the AI knows when to open it.

For a skill that depends on changing facts, decide [what to check again at runtime](research.md#what-the-resulting-skill-needs). Carry forward verified knowledge, pitfalls, interpretation and worked examples that change the outcome. Keep the research diary out. Identify sources and refresh triggers for facts that can change.

## Make checks work without the design conversation

Give each skill the routine decisions it can safely make. Identify a failure a novice might overlook and how the skill can prevent or resolve it. Define quality in the field's own terms at the step that creates the result. A writer might protect a distinctive voice while checking evidence. An importer might preserve each valid record while isolating broken ones. Where an exception matters, try two similar inputs that require different decisions. Give the skill the evidence to tell them apart. Fit this into the existing skill without adding routine planning or mandatory sections.

Check new and existing skills at the step that produces the result. Specify what to compare it against, how to handle failures and recheck corrections, and when to involve a person. Apply SKILL.md ground rule 5.

Try a fresh input using only the skill and its declared resources. Withhold the design chat, including examples and formats given only there. Compare the delivered work with doing the task directly. Check correctness, preserved choices and work left to the recipient. A walkthrough can expose a missing dependency. If an independent run is unavailable, mark it unverified.

## Where a rule goes

Decide by scope; each rule lives in exactly one place:

| Applies to | Goes in |
|---|---|
| Every request | `SKILL.md` |
| One kind of request | That kind's page in `references/` |
| Only a few cases | Its own page in `references/` |
| Several skills | One shared file, referenced from each skill |

## SKILL.md skeleton

Replace the example name with the folder name. Describe what the skill does and when to use it. Keep the quotes around the description so punctuation such as a colon is safe.

```markdown
---
name: meeting-notes
description: "Turn transcripts into meeting notes. Use when asked: Summarize this meeting or list action items."
---

# <Name>

## What it does
<two or three sentences: who it is for, what problem it solves, what good looks like, one example with its expected result>

## Ground rules
<Core limits and reasons. For file editing include the read-only default and scope limits from ground rule 4. Add its Git restrictions only for repository work.>

## Defaults
<adjustable preferences: language, length, format, where files go. What the user says wins>

## Decide what to do
| The user says | Do | Read |
|---|---|---|

## Steps
<Use the fewest steps that cover the work, output checks and failure handling. Keep required approvals and consequential decisions with the user.>

## Deliver
<what to hand over and what to report at the end>
```

## When to split into several skills

Split only when the AI's role and limits differ. For example, "help me understand this paper" (the AI may add explanations) and "help me edit my own article" (the AI may not add content, only make it clearer) should be two skills. A different output format alone, such as Word versus PDF, is not a reason to split.

## Separate entry points for different kinds of steps

When a workflow has steps that need judgment and steps that only follow an approved plan, give each kind its own short entry prompt, such as "research", "execute" and "review hard cases". Write the shared procedure once and have each entry refer to it, adding only what is specific to it. The follow-the-plan entries can then run on a lighter setup; see "Match effort to difficulty" in [workflow.md](workflow.md#make-it-efficient).

## Repository structure

```text
README.md        What this is and how to start (for people)
AGENTS.md        Maintenance rules for AI (all rules live here only)
CLAUDE.md        One line: read and follow AGENTS.md
CHANGELOG.md     Short notes on important changes
records/         Detailed records of major decisions and evaluations (big events only)
<skill or content folders>/
```

For projects with ongoing maintenance, open `AGENTS.md` with the outcome to preserve, who depends on it and how to tell whether a replacement method still delivers it without shifting work to the user. For a standalone skill, use "What it does" instead. Use the project's own language. For example, a meeting summary should help colleagues act on confirmed decisions. Test a suggestion that was discussed but never approved.

`AGENTS.md` should also state:

- What belongs in the repository and what does not (e.g. client data and passwords are never committed)
- How changes are made: say what will change, how to check it, how to record it
- When to adopt guidance under the [design principles](../SKILL.md#design-principles), including improvements demonstrated before anything breaks
- Ground rules that must not be weakened

## Check the entry points people use

Trace the most common request from the README through the files it loads to the delivered result. Try it with only what that entry point can access. For example, a copied link may open the main file but fail to load a reference, or a link tool may return a summary or an old stored copy. Compare what loaded with the current source. Check the linked path separately from an installed copy. Report inaccessible pages and the usable fallback. A local pass alone says nothing about a published version.

## Across repositories

For a shared change or a portfolio review, follow [continuity.md](continuity.md) for ownership, change order, compatibility and recovery.

- Each kind of information is owned by one repository. For example, product data is maintained only in the data repository; the website repository reads its exported version and never edits it, and reports problems back in an agreed format.
- Each skill lives in one repository only. Where it is needed elsewhere, install or reference it; do not copy it and edit the copies separately, or they drift apart.
- When an old version is retired, say at the top of its README where it moved, then archive it, so no one keeps editing two versions.

## Keeping it lean

Beyond the design principles in SKILL.md, two concrete habits:

- When the main file grows, first see what can be cut; move to its own page only what cannot be cut and is not needed by every request.
- Where the change is recorded, name the need or demonstrated benefit and what would make the guidance unnecessary. Use the existing record for the change.
