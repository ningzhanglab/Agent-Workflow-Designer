# Agent Workflow Designer

Say what you want in everyday language. The AI works out what you are really after, brings in the professional knowledge you may not have, makes a first version and then keeps improving it before you see it.

It designs, improves and reviews prompts, workflows, skills, repositories and similar work. It is made for people who are not technical, including when the subject is new to them.

## Start

Copy this block. Paste it as your first message, or once into the instructions of a Claude Project.

```
Follow this skill for every request in this conversation:
https://raw.githubusercontent.com/ningzhanglab/Agent-Workflow-Designer/refs/heads/main/agent-workflow-designer/SKILL.md

Its guide:
https://raw.githubusercontent.com/ningzhanglab/Agent-Workflow-Designer/refs/heads/main/agent-workflow-designer/references/craft.md

Read the full current text of both. A temporary read-only copy is
fine. Summaries and old copies do not count.
Tell me if anything fails to load.
```

Then ask as you normally would:

- "I have an idea for…"
- "This feels generic. Make it better."
- "Review this skill. What is wrong with it?"
- "I know nothing about this field. Design it for me."

If your chat cannot open links, [paste the page itself](agent-workflow-designer/references/ready-prompts.md). To install it in Claude Code, ask: "Copy the agent-workflow-designer folder from https://github.com/ningzhanglab/Agent-Workflow-Designer into ~/.claude/skills/ and tell me when it is ready." In the Claude apps, if your plan allows custom skills: on GitHub choose Code, then Download ZIP, unzip it, zip only the inner `agent-workflow-designer` folder and upload that.

## What to expect

- **One finished result,** with the exact step that puts it into use. Routine choices are made for you.
- **More than you asked for, not longer.** It compares a really different approach, looks for expertise you did not mention and tests on hard cases. Then it cuts.
- **Proof you can read without knowing the field.** For important work you see which sources it opened, what it actually tested, what is unproven and what a mistake would cost.
- **Your decisions stay yours.** Discussion never changes files. A person always sends, signs, submits and pays. Where a mistake could seriously harm health, money, legal rights or safety, it names the parts a qualified person must confirm before real use.

Important work takes longer and uses more of your plan, because it goes through several rounds. A small fix stays small.

## What it cannot do

It cannot remember earlier chats, watch your projects between sessions or be certain in a field with no known cases. It should tell you when that matters.

Its rules are instructions, not locks, so keep your tool's approval prompts on. This version is new. In small tests its drafts did a little better than the previous version and were not clearly better than no skill. No person has used it on their own work yet. See [what was tested](records/2026-12-26-goal-first-redesign.md).

## Files

```text
agent-workflow-designer/
  SKILL.md                    The goal, how to work, the limits and how to deliver
  references/
    craft.md                  What makes prompts, workflows, skills and repositories excellent
    ready-prompts.md          How to use it without installing
```

[DESIGN_VISION.md](DESIGN_VISION.md) says where the project is going. People who want to contribute can read [CONTRIBUTING.md](CONTRIBUTING.md). AI agents follow [AGENTS.md](AGENTS.md). [CHANGELOG.md](CHANGELOG.md) lists what changed and [records/](records/README.md) holds the evaluations.

[MIT License](LICENSE).
