# Agent Workflow Designer

Describe the result you want in everyday language. The AI designs a prompt, workflow, skill or repository, checks its work and recommends when to stop. You decide important trade-offs. You can also ask it to proceed directly within a clear scope.

Use it across the AI projects you choose to share. It can coordinate design, quality checks and maintenance while specialist skills handle their own subject matter. It works with the files and access available in the current session.

## What it can do

| You have | You get |
|---|---|
| Just an idea | A prompt for a one-off task. For larger jobs, a recommended direction, alternatives when useful, a short plan to approve, then a working first version |
| A task you want AI to do well | A ready-to-copy prompt |
| A recurring job that feels messy | A workflow that accounts for errors, waiting, manual corrections and future changes |
| A requirement that changed | A check of affected files, existing uses to protect and a recovery plan for risky changes |
| Several related projects | A map of shared responsibilities, conflicting versions and which changes to make first |
| Work moving to a new chat or teammate | A copyable handoff with decisions, evidence, unresolved risks and the next step |
| A question about performance | A comparison of equivalent work when measurable, with estimates and unknowns labeled |
| A decision about whether to start using something | A recommendation based on what was checked, the remaining risk and whether further work is worthwhile |
| A final check or "check again" | A checklist with evidence. Repeat checks show which issues are resolved, still open, unverified or new. Files stay unchanged unless you request fixes |
| An audit request | Findings with evidence and suggested fixes, with your files left unchanged |
| A skill or repository that has grown messy | A review, a redesign plan, and the revised version |

For example, ask "Review these projects together. Which parts should we share, what could break, and what should we change first?" For ongoing comparisons, share earlier results or an accessible project history. The skill runs when invoked and cannot monitor projects in the background.

## How to read the recommendation

For substantial work or a requested check, look for a short verdict in your language.

- **Ready to use** means the key requirements and critical risks were checked for the stated use. You can stop here.
- **Trial only** means a limited use works. The reply tells you where to draw the line and what remains uncertain.
- **Hold** means a required result failed, a critical risk is untested or a safe working path has yet to be shown.

For example, a report workflow tested on sample notes can be tried on more samples. If it mixes two clients' notes, hold it back until that failure is fixed and checked. Reaching the review limit alone never earns a pass.

Improvement suggestions use **Must fix**, **Worth doing**, **Later** or **Skip**. These tell you where effort pays off. The verdict tells you whether you can use the current result.

## Principles

- **Question the proposed solution.** If an existing skill can meet your goal, expect a comparison before adding another.
- **Protect what works.** Follow a changed rule to its users, test the familiar path and look for obsolete work that can safely go.
- **Match effort to risk.** Keep routine work short. Preserve important decisions and plan recovery when a change is hard to undo.

- **Follow the whole job.** Check the sources, people and downstream uses affected by a change. Consider what happens when volume grows or a shared preference changes.
- **Count your time too.** A faster draft that leaves you with more manual corrections can be a poor trade. Compare the complete job.
- **Check proactively.** For important work, seek a fresh review when available and authorized. Report missing evidence and retry real failures after fixing their cause.

- **Read everything on the first pass.** On follow-up, check that the earlier reading covers the new question and is still current. Read what is missing and any changes, and check what depends on them. Repeat the full read when coverage is uncertain. A follow-up that changes the kind of task is handled as a new request.
- **Less is more.** Every rule must answer a real problem. Too many rules interfere with each other.
- **Define success early.** Agree on what to protect. Report failures with evidence, including where a required item was missing. Flag anything that could not be checked.
- **Never leaves you stuck.** When you can't decide, it gives its best recommendation with a real reference to compare against, or decides for you if you ask.
- **Plan by impact.** A one-line change can break another project. Keep the old interface working until the transition is verified. Approve the plan once or ask to proceed directly. A new consequential choice still needs a decision.
- **Cut repetition, not verification.** Faster by not redoing work, never by skipping checks.
- **Quiet checks during editing.** The final check uses your requirements or agreed checklist. It stops when no new important issues appear or the review limit is reached. You get the result first, plus a line or two on what only you can judge and any fixes the AI could not verify.
- **Judge by results.** Compare new, old, and no version on the same real task.

## Quick start: copy a link

No download and no zip file. Copy one of the two blocks below, paste it into your AI, and replace the last line with your task.

**In a chat window** (Claude, or any AI chat that can open web links). It works for that one conversation; paste it again in a new chat. In a long chat, if the AI seems to stop following the skill, say: "Follow the skill again from step 1 for this request."

```
<<<<<<< Updated upstream
Please read this skill:
https://raw.githubusercontent.com/ningzhanglab/Agent-Workflow-Designer/main/agent-workflow-designer/SKILL.md

Use it for every task it covers throughout this conversation, including
requests to design, improve or review a prompt, workflow, skill or repository.
Recognize when a discussion turns into a design request such as "make that
into a prompt" without waiting for me to name the skill again. Answer
unrelated questions directly.

When it points to a page such as references/prompt.md, open that page at the
same address, with SKILL.md replaced by the page's path. Resolve links
inside a page relative to that page. Tell me which pages you opened and
which you could not load. A page that comes back only as a summary or
paraphrase, not its full text, counts as not loaded. If the main file fails,
tell me to use prompt 4 from the README and do not claim to have used the
skill.
If delivering immediately, put that note after the result.
=======
Read and follow this skill throughout our conversation:
https://raw.githubusercontent.com/ningzhanglab/Agent-Workflow-Designer/main/agent-workflow-designer/SKILL.md

Apply it to all relevant requests and follow-ups.
Read required references in full. Report anything
you cannot load. Never claim to have read missing content.
>>>>>>> Stashed changes

My task:
[Your request]
```

**In Claude Code** (installs it once for all your projects). Paste this, then start a new session:

```
Install the Claude skill from https://github.com/ningzhanglab/Agent-Workflow-Designer :
copy its agent-workflow-designer folder into my personal skills folder,
~/.claude/skills/, then tell me when it is ready.
```

After that, just say something like "I have an idea…" or "help me improve this skill".

If your chat cannot open links, use the zip install below or one of the [copy-and-paste prompts](#no-skill-use-a-prompt).

## Install

The skill lives in [`agent-workflow-designer/`](agent-workflow-designer/SKILL.md).

- **Claude apps:** zip the `agent-workflow-designer` folder and upload it as a custom skill, if your plan allows custom skills. See Anthropic's help center for the current steps.
- **Claude Code:** copy the folder into `~/.claude/skills/` for all your projects, or into a project's `.claude/skills/` for that project only. See the Claude Code documentation on skills for details.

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
    review.md              Reviewing and redesigning something existing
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
