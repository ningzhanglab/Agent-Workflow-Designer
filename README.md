# Agent Workflow Designer

Describe the result you want in everyday language. The AI designs a prompt, workflow, skill or repository, anticipates problems you may not know to ask about and checks the result. It handles routine choices within your instructions. You decide important trade-offs. You can also ask it to proceed directly within a clear scope.

Use it across the AI projects you choose to share. It can coordinate design, quality checks and maintenance while specialist skills handle their own subject matter. It works with the files and access available in the current session.

**Discussion is the default.** Ask for ideas, show examples or say what feels wrong. Drafts stay in chat and files stay untouched. Choosing “option A” or saying “continue” during discussion keeps you in discussion. Say “apply option A to the template” or “implement phase one” to authorize that work. A local commit does not authorize a push or pull request. Merging requires an explicit instruction. You can narrow or stop work at any time.

See the [design direction](AGENTS.md#design-direction) for what future versions should preserve as tools and methods change.

## What it can do

| You have | You get |
|---|---|
| A quick opinion or a challenge to earlier advice | A short judgment with the key reason, reconsidered when the evidence changes |
| Examples you like | A pattern tested on fresh content, with incidental details left out |
| Feedback like “it feels generic” | A concrete explanation and a small sample revision that keeps what works |
| Inconsistent results | A comparison of the input, draft and delivered result to locate where things went wrong |
| A layout that feels generic or cluttered | A simple design without the AI-generated feel |
| A field you don't know well | Checks for overlooked requirements and proven alternatives, with sources for key decisions and limits on unverified advice |
| Just an idea | A prompt for a one-off task. For larger jobs, a recommended direction, alternatives when useful, a short plan and a working first version once authorized |
| A task you want AI to do well | A ready-to-copy prompt |
| A recurring job that feels messy | A workflow that accounts for errors, waiting, manual corrections and future changes |
| A requirement that changed | A check of affected files, existing uses to protect and a recovery plan for risky changes |
| Several related projects | A map of shared responsibilities, conflicting versions and which changes to make first |
| Work moving to a new chat or teammate | A copyable handoff with decisions, evidence, unresolved risks and the next step |
| A question about performance | A comparison of equivalent work when measurable, with estimates and unknowns labeled |
| A decision about whether to start using something | A recommendation based on what was checked, the remaining risk and whether further work is worthwhile |
| A checklist that misses the point | Examples of what it could wrongly accept or reject, with a suggested correction |
| A final check or "check again" | A checklist with evidence. Repeat checks show which issues are resolved, still open, unverified or new. Files stay unchanged unless you request fixes |
| A specific question like "Does this entry link the pull request?" | A direct answer backed by evidence. A broader review happens only if you ask for one |
| An audit request | Findings with evidence and suggested fixes, with your files left unchanged |
| A skill or repository that has grown messy | A review, a redesign plan, and the revised version |

For example, ask "Review these projects together. Which parts should we share, what could break, and what should we change first?" For ongoing comparisons, share earlier results or an accessible project history. The skill runs when invoked and cannot monitor projects in the background.

## How to read the recommendation

For substantial builds or edits, audits, final checks and readiness questions, look for a short verdict in your language.

- **Ready to use** means the key requirements and critical risks were checked for the stated use. You can stop here.
- **Trial only** means a limited use works. The reply tells you where to draw the line and what remains uncertain.
- **Hold** means a required result failed, a critical risk is untested or a safe working path has yet to be shown.

For example, a report workflow tested on sample notes can be tried on more samples. If it mixes two clients' notes, hold it back until that failure is fixed and checked. Reaching the review limit alone never earns a pass.

Improvement suggestions use **Must fix**, **Worth doing**, **Later** or **Skip**. These tell you where effort pays off. The verdict tells you whether you can use the current result.

## Principles

- **Question the proposed solution.** Expect a comparison with simpler options, including keeping what works. If you challenge a recommendation, the AI checks the evidence and explains why it stands or changes.
- **Research when it matters.** The AI starts with what you have. When a gap could change the decision, it looks for evidence online if allowed and available. It tells you what it could not verify. A new skill only repeats a lookup when its task needs fresh information.
- **Protect what works.** Follow a changed rule to its users, test the familiar path and look for obsolete work that can safely go.
- **Match effort to risk.** Quick opinions stay brief. Explore relevant alternatives before committing to a design. Keep critical checks even on a short request.
- **Follow the whole job.** Check the sources, people and downstream uses affected by a change. A clearer instruction for a writer may disappear from the report readers see. Consider what happens when volume grows or a shared preference changes.
- **Count your time too.** A faster draft that leaves you with more manual corrections can be a poor trade. Compare the complete job.
- **Check proactively.** For important work, seek a fresh review when available and authorized. Report missing evidence and retry real failures after fixing their cause.
- **Read the full original within scope.** A narrow question needs the complete relevant source and dependencies. A whole review covers the full project. Reuse earlier reading only if it still covers the question and is current.
- **Follow the current request.** A switch from discussion to "turn that into a prompt" calls for a fresh look at the goal and audience. A later "check again" leaves files unchanged unless you ask for repairs.
- **Keep design plain.** Visual work is simple and built from your content, without the AI-generated feel. Everything else is up to you.
- **Less is more.** Combine overlapping guidance before adding a rule for a real need.
- **Define success early.** Separate requirements from preferences and agree on what to protect. For important or recurring work, check whether a bad result could pass or a good one could fail. Report gaps in the evidence.
- **Test reusable skills on their own.** Both new builds and reviews check a fresh input without the design conversation. A walkthrough alone leaves independent use unverified. People handle sending messages, signing, submitting forms and paying.
- **Help with decisions.** Expect one recommendation unless there is a real trade-off or you ask for options. Reusable skills take on routine decisions too. Delegating a choice does not authorize edits.
- **Look for a better result.** Compare promising alternatives against the same goal. Check the insight in a draft, what readers notice first in a design or how a fix handles a similar failure. Stop when extra work adds little.
- **Plan by impact.** A one-line change can break another project. Keep the old interface working until the transition is verified. A plan alone includes acceptance checks and stops before edits. Approve the plan once or ask to proceed directly. A new consequential choice still needs a decision.
- **Avoid repeated work.** Reuse verified results while keeping fact-checks and human decisions.
- **Quiet checks during editing.** The final check uses your requirements or agreed checklist. It stops when no new important issues appear or the review limit is reached. You get the result first, plus a line or two on what only you can judge and any fixes the AI could not verify.
- **Judge by results.** Compare the new skill, the previous version and no skill on the same real task.

## Quick start: copy a link

Nothing to install. Copy this block as it is:

```
Follow this skill for every request in this conversation:
https://raw.githubusercontent.com/ningzhanglab/Agent-Workflow-Designer/refs/heads/main/agent-workflow-designer/SKILL.md

Read the full current text and the guides it needs using read-only
access. Summaries and old copies do not count. Keep discussion in chat
unless I explicitly request file changes or a defined implementation.
Tell me if anything fails to load.
```

- **For every chat in a Claude Project:** paste it once into the project instructions. Then type each task in the chat.
- **For a single chat:** paste it as your first message and add your task below it.

Each new chat fetches the skill again, so you do not update it by hand. Some link tools may still return an old copy; the block asks the AI to tell you when that happens. If the AI loses track in a long chat, say "Follow the skill again from step 1 for this request."

If you pasted an earlier version of this block, replace it. The older link (`/main/` without `refs/heads`) could return an outdated stored copy in some tools.

If your chat cannot open links, paste [prompt 4](agent-workflow-designer/references/ready-prompts.md#4-general-purpose).

## Install instead (optional)

Install the skill if you want to use it without a link. You then need to reinstall it to get updates. The skill lives in [`agent-workflow-designer/`](agent-workflow-designer/SKILL.md).

- **Claude apps:** zip the `agent-workflow-designer` folder and upload it as a custom skill, if your plan allows custom skills. See Anthropic's help center for the current steps.
- **Claude Code:** paste the prompt below, then start a new session. It installs the skill for all your projects. For one project only, use that project's `.claude/skills/` folder.

```
Install the Claude skill from https://github.com/ningzhanglab/Agent-Workflow-Designer :
copy its agent-workflow-designer folder into my personal skills folder,
~/.claude/skills/, then tell me when it is ready.
```

Then just say something like "I have an idea…" or "help me improve this skill".

## No skill? Use a prompt

For everyday use without links or installation, copy prompt 4. For repository edits, choose a tool with file access. See [ready-prompts.md](agent-workflow-designer/references/ready-prompts.md).

1. Improve a skill or repository
2. Final check: a complete, finite check instead of asking "check again" over and over
3. When you only have an idea
4. General purpose, including cross-project planning, checks and handoffs

## Structure

```text
agent-workflow-designer/
  SKILL.md                 Defaults, design, checks and readiness decisions
  references/
    continuity.md          Cross-project changes, recovery, decisions and handoffs
    from-idea.md           From a one-sentence idea to a framework
    prompt.md              Writing or improving a prompt
    workflow.md            Workflow design and performance comparisons
    skill-repo.md          Skill and repository structure
    research.md            Finding evidence and deciding what to check again
    review.md              Examples, feedback, acceptance criteria and redesign
    ready-prompts.md       Prompts to copy and paste
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for human contributors and [AGENTS.md](AGENTS.md) for AI-agent maintenance instructions. `CLAUDE.md` and `.github/copilot-instructions.md` are one-line pointers to `AGENTS.md`; keep the rules in `AGENTS.md` only.

## Project history

- [CHANGELOG.md](CHANGELOG.md) summarizes significant user-facing changes.
- [records/](records/README.md) holds detailed records of major design decisions and evaluations.
- Git history is the authoritative record of file changes.

## License

This project uses the [MIT License](LICENSE). Include the copyright and permission notices when sharing copies or substantial portions.
