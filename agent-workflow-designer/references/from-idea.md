# Designing a framework from just an idea

A short request may call for a direct answer, a prompt or a reusable system. Respect the requested form. When it is open, choose the simplest approach that meets the standard the work needs.

## Step 1: Check what already exists

Use available examples and authorized sources to infer the intended result. Check whether existing work is worth reusing and what a fresh approach would improve. For shared projects see [continuity.md](continuity.md).

## Step 2: Clarify what matters

Start with the expert's first decisions from SKILL.md step 2. They show which questions matter. [Learn from examples](review.md#learn-from-examples-and-feedback). Infer audience, purpose, output and frequency where possible. Ask only about unresolved choices that would change the result, following Defaults.

## Step 3: Recommend a direction

Use [research.md](research.md) when evidence could change the choice. Compare plausible approaches on the same case. Surface only trade-offs the user needs to decide.

## Step 4: A short plan, then the framework behind it

Follow SKILL.md step 2. For a requested plan, explain what the user will get, what they must supply, what the first version leaves out and how they will know it works. Keep internal design choices quiet unless they affect the decision.

## Step 5: Build the first version

Work within ground rule 4. For a [prompt](prompt.md), try it on the intended task. For recurring work, make one complete use possible, including essential exceptions. Use [workflow.md](workflow.md) for handoffs and [skill-repo.md](skill-repo.md) for structure when needed.

Apply SKILL.md steps 3 and 4. Give a reusable workflow a starter request and a practice case with its expected result. For example, a weekly report should preserve an unresolved decision even when the rest of the notes are complete.

## Step 6: Improve after real use

[Review the results](review.md) before expanding. Reconsider deferred ideas when evidence warrants them. Apply only authorized changes.

## Example

**The idea:** "I want AI to help my team write weekly client reports."

**What already exists:** The team already keeps meeting notes for each client in one shared folder. The report workflow can read those notes instead of collecting the information again.

**What is known:** Used by the team; consistent quality matters most; produces a document; once a week per client.

**Possible directions if the trade-off matters:**
- Light: one prompt; a teammate pastes the week's notes and gets a draft. Least effort, but everyone will use it a little differently.
- Standard (recommended): one skill that reads the client's notes folder and writes the report in a fixed structure. Reuses the existing notes and gives the team one shared way of working.
- Full: adds a metrics dashboard and an email draft for a teammate to review and send. Consider this only if the team needs those outputs.

**Short plan (as shown to the user):**
- You get: a weekly draft report for each client, written from that client's meeting notes in the same structure every time.
- You prepare: 2 past reports the team considers good.
- Day to day: ask for "this week's report for [client]", read the draft, fill any gaps it marks, then send it yourself.
- Not in the first version: metrics, charts, email drafts.
- Approval checklist: Does each draft use only that client's notes? Does it follow the agreed format? Are gaps flagged for the teammate who reviews and sends it?

**Behind the plan (worked out, not shown):** the workflow (read notes → list events, decisions and open issues → draft → teammate reviews → export), the folder structure, and the ground rule that answers the likely pitfall: the AI may fill gaps with plausible but invented progress, so it reports only what the notes say and marks gaps.
