# Agent Workflow Designer

Design prompts, workflows, and Claude skills from a simple idea — built for non-technical users.

You don't need to know what a good prompt looks like, or how a skill or repository should be organized. Describe what you want, even in one sentence. The AI thinks ahead for you: it reads your material, asks a few multiple-choice questions, recommends a plan, points out problems you may not have noticed, and hands you something you can use right away. You only choose and approve.

## What it can do

| You have | You get |
|---|---|
| Just an idea | A prompt for a one-off task. For larger jobs, a recommended direction, alternatives when useful, a short plan to approve, then a working first version |
| A task you want AI to do well | A ready-to-copy prompt |
| A recurring job that feels messy | A step-by-step workflow with clear checkpoints |
| An audit request | Findings with evidence and suggested fixes, with your files left unchanged |
| A skill or repository that has grown messy | A review, a redesign plan, and the improved version |

## Principles

- **Read everything first.** Before any suggestion or prompt, it reads the whole skill or repository (every page, script, test, and the change history) and tells you what it read.
- **Less is more.** Every rule must answer a real problem. Too many rules interfere with each other.
- **Right the first time.** It aims to finish and meet your goal in one go, with few rounds of "not quite, try again". It reads everything first, agrees a checklist with you for larger jobs, and keeps each rule and preference in one place, so a change you ask for lands the first time.
- **Never leaves you stuck.** When you can't decide, it gives its best recommendation with a real reference to compare against, or decides for you if you ask.
- **Plan first for big jobs.** You approve the direction before anything is built.
- **Cut repetition, not verification.** Faster by not redoing work, never by skipping checks.
- **Checks that end, done quietly.** The final check uses your requirements or agreed checklist. It stops when no new important issues appear or the review limit is reached. You get the result first, plus a line or two on what only you can judge, not the AI's working.
- **Judge by results.** Compare new, old, and no version on the same real task.

## Quick start: copy a link

No download and no zip file. Copy one of the two blocks below, paste it into your AI, and replace the last line with your task.

**In a chat window** (Claude, or any AI chat that can open web links). It works for that one conversation; paste it again in a new chat.

```
Please read this skill and use it as your instructions for this conversation:
https://raw.githubusercontent.com/ningzhanglab/Agent-Workflow-Designer/main/agent-workflow-designer/SKILL.md

When it points to a page such as references/prompt.md, open that page at the
same address, with SKILL.md replaced by the page's path. Tell me which pages you opened.
If delivering immediately, put that note after the result.

My task:
[Your idea in a sentence or two, or attach your files]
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

Four standalone prompts need no installation. For repository edits, choose a tool with file access. See [ready-prompts.md](agent-workflow-designer/references/ready-prompts.md).

1. Improve a skill or repository
2. Final check: a complete, finite check instead of asking "check again" over and over
3. When you only have an idea
4. General purpose

## Structure

```text
agent-workflow-designer/
  SKILL.md                 Role, steps, and design principles (read every time)
  references/
    from-idea.md           From a one-sentence idea to a framework
    prompt.md              Writing or improving a prompt
    workflow.md            Designing a workflow, and making it efficient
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
