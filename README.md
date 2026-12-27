# Agent Workflow Designer

Describe the result you want in everyday language. The AI designs a prompt, workflow, skill or repository, anticipates problems you may not know to ask about and checks the result. It handles routine choices within your instructions. You decide important trade-offs. You can also ask it to proceed directly within a clear scope.

Use it across the AI projects you choose to share. It can coordinate design, quality checks and maintenance while specialist skills handle their own subject matter. It works with the files and access available in the current session.

**Discussion is the default.** Ask for ideas, show examples or say what feels wrong. Drafts stay in chat and files stay untouched. Choosing “option A” or saying “continue” during discussion keeps you in discussion. Say “apply option A to the template” or “implement phase one” to authorize that work. A local commit does not authorize a push or pull request. Merging requires an explicit instruction. You can narrow or stop work at any time.

The [design vision](AGENTS.md#design-vision) explains what future versions should preserve and what they can rethink.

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

If your chat cannot open links, paste [the offline prompt](agent-workflow-designer/references/ready-prompts.md#copy-this-block).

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
| An audit request | Findings grounded in past decisions and actual results. The recommendation may be to keep what works. Files stay unchanged |
| A skill or repository that has grown messy | A review and a proposed redesign, with changes applied only on request |

For example, ask "Review these projects together. Which parts should we share, what could break, and what should we change first?" For ongoing comparisons, share earlier results or an accessible project history. The skill runs when invoked and cannot monitor projects in the background.

## How to read the recommendation

For substantial builds or edits, audits, final checks and readiness questions, look for a short verdict in your language.

- **Ready to use** means the key requirements and critical risks were checked for the stated use. You can stop here.
- **Trial only** means a limited use works. The reply tells you where to draw the line and what remains uncertain.
- **Hold** means a required result failed, a critical risk is untested or a safe working path has yet to be shown.

For example, a report workflow tested on sample notes can be tried on more samples. If it mixes two clients' notes, hold it back until that failure is fixed and checked. A missing test limits what the agent can claim.

Improvement suggestions use **Must fix**, **Worth doing**, **Later** or **Skip**. These tell you where effort pays off. The verdict tells you whether you can use the current result.

## How the agent works

It tries the simplest approach and adds guidance only where needed. Your preferences override defaults while permissions and safety limits stay in force. It separates the goal from a suggested solution or a test example. When a professional standard, changing fact or unfamiliar field matters, it checks the evidence and explains any important gaps. It can challenge a first draft, try a different approach and check what the recipient actually gets. New ideas can earn a place through demonstrated value even before anything breaks. A simple request stays simple.

For example, a faster weekly report can leave you doing the reconciliation. The agent checks who resolves discrepancies and whether the totals can be trusted before calling that a gain. When possible, it tests a reusable solution on a real case that did not shape the design.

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

Copy [one self-contained prompt](agent-workflow-designer/references/ready-prompts.md#copy-this-block) and add your request. The same block handles a review, a final check, a rough idea or a general task. The four original links now lead to examples or directions for that block. Use a tool with file access for edits.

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
    ready-prompts.md       One offline prompt and task examples
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for human contributors and [AGENTS.md](AGENTS.md) for AI-agent maintenance instructions. `CLAUDE.md` and `.github/copilot-instructions.md` are one-line pointers to `AGENTS.md`; keep the rules in `AGENTS.md` only.

## Project history

- [CHANGELOG.md](CHANGELOG.md) summarizes significant user-facing changes.
- [records/](records/README.md) holds detailed records of major design decisions and evaluations.
- Git history is the authoritative record of file changes.

## License

This project uses the [MIT License](LICENSE). Include the copyright and permission notices when sharing copies or substantial portions.
