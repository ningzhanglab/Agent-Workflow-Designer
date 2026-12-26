# Designing a framework from just an idea

The user has a one-sentence idea, such as "I want AI to help my team write weekly client reports", with no material and no details. Your job is to turn the idea into a complete framework that can actually be used.

## Step 1: Check what already exists

Check existing skills, repositories and similar work using ground rule 2 in SKILL.md.

- If something already covers part of the idea, consider extending it. For work spanning projects, use [continuity.md](continuity.md) to identify the right owner before proposing a new skill.
- Reuse existing rules, style and folder conventions so the new piece fits with the old.
- Tell the user in one sentence what can be reused and why.

## Step 2: Clarify what matters

When the user supplies examples, [infer and test the pattern](review.md#learn-from-examples-and-feedback) before asking them to describe it.

Follow the question limits in Defaults. Ask only what would change the framework, usually:

1. **Who will use it?** Me / My team / Clients or customers / The public
2. **What should it solve most?** Consistent quality / Saving time / One shared way of working / Something new
3. **What does it produce?** A document / A spreadsheet / Images / Other
4. **How often?** Once / Weekly or daily / Once per client or project

If a one-off task qualifies as small under Defaults, use [prompt.md](prompt.md) and finish with the small-job check and delivery in SKILL.md. Skip the remaining steps.

## Step 3: Recommend a direction

Before offering directions, check what could make the result unusable for this audience. Resolve material gaps with [research.md](research.md) and use the resulting checks to compare options.

Lead with the best fit. If the choice matters to the user, compare clearly different directions (see Defaults), for example "light: one prompt", "standard: one skill", "full: a skill plus a workflow plus a reference library". Explain the relevant trade-off briefly.

## Step 4: A short plan, then the framework behind it

With a direction chosen by the user or delegated to you, follow the plan and acceptance checklist in SKILL.md step 2. Cover what they will get, what they need to prepare, how it will work day to day, and what the first version leaves out. If approval is needed, keep the decision brief. In a real-task comparison, a planning table shown to the user cost more than it helped.

Work out the framework below. Put it in files only within the authorization in SKILL.md ground rule 4.

| Part | What to work out |
|---|---|
| One-sentence goal | Who it is for and what problem it solves |
| Input and output | What material the user provides; what it produces and in what format |
| Workflow | A step table: what each step does, what it hands over, who approves; see [workflow.md](workflow.md) |
| Structure | Which files and folders are needed, as a simple tree; see [skill-repo.md](skill-repo.md) |
| Ground rules | Things it must never do, such as inventing facts or leaking private data |
| Defaults | Choices the user may want to adjust later, such as language, length and style, and where each lives |
| First version: in and out | The first version does only the core workflow; everything else goes on a "later" list |
| What the user should prepare | For example 2 or 3 examples of good results, house rules, common reference material |
| Likely pitfalls | Common problems for this kind of work and how the framework prevents them |
| How to test | Which real task to try the first version on, and what to look at |

## Step 5: Build the first version

Build the chosen form once Defaults in SKILL.md permits it, then prove it as step 3 describes. For a prompt alone, use [prompt.md](prompt.md).

- Keep the scope small and the quality high: one complete workflow that runs from start to finish, proved by use as SKILL.md step 3 describes before the user relies on it.
- Write only the rules that are clearly needed. Try further ideas on real examples and add those that improve the result. Untested rules are what make projects messy later.
- Include a task-specific starter prompt and practice examples from the checks in SKILL.md step 3. For the report below, try complete notes and notes with an unresolved decision. A good draft keeps the decision open.

Run the final check and deliver as described in SKILL.md steps 3 and 4.

## Step 6: Improve after real use

After the user tries it, diagnose the results and propose improvements. Apply only authorized changes.

- Use the real-use feedback process in SKILL.md step 4.
- Add items from the "later" list one at a time once the first version is stable.
- From here on, this is improving something that exists; follow [review.md](review.md).

## Example

**The idea:** "I want AI to help my team write weekly client reports."

**What already exists:** The team already keeps meeting notes for each client in one shared folder. The report workflow can read those notes instead of collecting the information again.

**Answers to the questions:** Used by the team; consistent quality matters most; produces a document; once a week per client.

**Three directions:**
- Light: one prompt; a teammate pastes the week's notes and gets a draft. Least effort, but everyone will use it a little differently.
- Standard (recommended): one skill that reads the client's notes folder and writes the report in a fixed structure. Reuses the existing notes and gives the team one shared way of working.
- Full: adds a metrics dashboard and an email draft for a teammate to review and send. Bigger effort; worth it once the standard version is stable.

**Short plan (as shown to the user):**
- You get: a weekly draft report for each client, written from that client's meeting notes in the same structure every time.
- You prepare: 2 past reports the team considers good.
- Day to day: ask for "this week's report for [client]", read the draft, fill any gaps it marks, then send it yourself.
- Not in the first version: metrics, charts, email drafts.
- Approval checklist: Does each draft use only that client's notes? Does it follow the agreed format? Are gaps flagged for the teammate who reviews and sends it?

**Behind the plan (worked out, not shown):** the workflow (read notes → list events, decisions and open issues → draft → teammate reviews → export), the folder structure, and the ground rule that answers the likely pitfall: the AI may fill gaps with plausible but invented progress, so it reports only what the notes say and marks gaps.
