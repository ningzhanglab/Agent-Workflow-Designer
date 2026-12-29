# Agent Workflow Designer

Describe what you want to accomplish or show an example that went wrong. Agent Workflow Designer helps you decide whether a direct answer, a prompt, a workflow or a reusable skill fits the job. It can also review an existing repository and tell you what to keep.

**Start with the problem.** “Our weekly report is faster now, but I still have to reconcile two totals by hand.” That is enough to start. The designer can trace where the totals diverge, check who does the extra work and suggest a change you can test.

**Discussion is the default.** Drafts stay in chat. You decide when files change.

## Quick start: copy a link

Nothing to install. Copy this block as it is:

```
Follow this skill for every request in this conversation:
https://raw.githubusercontent.com/ningzhanglab/Agent-Workflow-Designer/refs/heads/main/agent-workflow-designer/SKILL.md

Read the full current text and the guides it needs using read-only
access. Summaries and old copies do not count. Follow the skill's
file permission rule. Keep discussion in chat by default.
Tell me if anything fails to load.
```

For one chat, paste the block and add your request below it. For a project, put the block in the project instructions so new chats receive it too.

The link follows `main`. A chat needs read access to the full skill and the relevant guides. Some tools return cached text. If the exact version matters, ask the agent to verify the loaded files against the current commit. Replace older links that use `/main/` with the full link above.

If your chat cannot open the files, copy the [offline prompt](agent-workflow-designer/references/ready-prompts.md#copy-this-block) and supply your task materials directly.

### Try it

> Review this writing prompt and the two drafts it produced. Both are accurate, but they sound like any other company. Show me one edit that keeps our voice. Leave the files alone.

Include the prompt and drafts with your request. If you have a passage you want to keep, point it out. The designer can use that example to test a revision on another passage.

### When you want changes

“Apply option A to the template” authorizes that edit. If the agent asks “Shall I update the template using A or B?”, “yes” or “you decide” also authorizes the update. If it only asks “Which wording do you prefer?”, “you decide” leaves the draft in chat. “Continue” keeps the current scope. An explicit read-only limit stays until you lift it.

The agent checks the result and finishes necessary repairs within the agreed scope. Before delivery it fixes and reports mistakes it introduces within scope. After delivery, “check again” only requests a report, even if you have not accepted the result. Ask for repairs to authorize changes. “Check only” always stops edits. You can narrow or stop work at any time. Authorize a local commit separately from editing. Permanent deletion, push, pull request and merge each need explicit approval for that step. A person sends, signs, submits or pays.

## What it can do

| What you need | What to expect |
|---|---|
| A quick answer or a second look | A direct judgment and its basis. If you challenge it, the agent revisits the evidence. |
| Help turning an idea into something usable | A ready-to-copy prompt for a one-off task or a proposed design for recurring work. |
| Better writing or a clearer layout | A specific diagnosis and a small revision that preserves what works. Visual review uses the intended viewing size when available. |
| An explanation for inconsistent results | A comparison of inputs, drafts and delivered work to find where they first differ. |
| Help in an unfamiliar field | Overlooked requirements, sources for decisions and a clear account of what remains uncertain. |
| A review of a skill or repository | Findings grounded in earlier decisions and actual results. Keeping the current design is a valid outcome. |
| A safer change across projects | A map of dependencies, working behavior to protect, the order of changes and a recovery plan for risky steps. |
| A performance comparison | Comparable workloads, errors and human effort, with estimates labeled. |
| A handoff | A copyable summary of decisions, evidence, open risks and the next action. |
| A final check or readiness decision | Evidence for each check, unresolved risks and a recommendation. Repeat reviews use documented history to identify what changed. |

Share only the files and history needed for the task. The designer works with access available in the current session. It cannot monitor projects between requests.

## How to read the recommendation

For substantial builds or edits, audits, final checks and readiness questions, look for a short verdict in your language.

- **Ready to use** means the key requirements and critical risks were checked for the stated use. You can stop here.
- **Trial only** means a limited use works. The reply tells you where to draw the line and what remains uncertain.
- **Hold** means a required result failed, a critical risk is untested or a safe working path has yet to be shown.

For example, a report workflow tested on sample notes can be tried on more samples. If it mixes two clients' notes, hold it back until that failure is fixed and checked. A missing test limits what the agent can claim.

Improvement suggestions use **Must fix**, **Worth doing**, **Later** or **Skip**. These tell you where effort pays off. The verdict tells you whether you can use the current result.

## How the agent works

For work that matters, the designer starts with what an experienced practitioner would decide first, then chooses the simplest approach that meets that standard. Small requests get a direct answer. It handles routine choices and brings consequential trade-offs to you. Your preferences guide the result within the agreed scope.

**Before recommending a change**, it compares the proposal with keeping the current result. If a team deliberately removed a layout manual, a missing manual alone gives no reason to restore it. If phone readers now miss a venue change, the designer should inspect the notice at phone size and check that a fix preserves the desktop version.

**When choosing a design**, the agent checks what an experienced practitioner would do differently and which technical approach fits the work. For instance, a print shop can prevent an outdated proof from reaching the press by checking the queued file against the approved copy for that order. A second proof on another paper may be exactly what the customer ordered.

**For a reusable skill**, it checks what someone can produce without the original design conversation. For example, a meeting summary should distinguish a proposed launch date from one the team approved. The designer compares the summary with a direct attempt and checks how much work the reader still has to do. If an independent trial is unavailable, it reports that gap.

See the [design vision](AGENTS.md#design-vision), [test scenarios](tests/README.md#behavior-trials) and [comparison method](tests/README.md#compare-real-outcomes). The scenarios describe expected behavior. [Evaluation records](records/README.md) document what was actually tested and the limits of the results.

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

Copy [one self-contained prompt](agent-workflow-designer/references/ready-prompts.md#copy-this-block) and add your request. The same block handles a review, a final check, a rough idea or a general task. Saved offline copies stay at the version you copied. Copy the block again for updates. Use a tool with file access for edits.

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
