# Writing or improving a prompt

## Find out first

- **Which AI will use it.** A chat window, or a tool like Claude Code or Cursor that can read files and take actions? Leave out anything the AI cannot do, such as "run the tests" in a plain chat window.
- **Once, or long term.** A long-term prompt (custom instructions, CLAUDE.md) should be general and short; a one-off prompt can be specific.
- **What success looks like.** Best if the user can say it; if not, set a standard for them and list it as an assumption.

## Often missed

You already know how to write a prompt. These are the parts most often left out:

- **What to do when unsure:** make an assumption and list it, offer options, or stop and ask. Say which.
- **Order and context.** Arrange the material so the intended tool can find the task and its evidence. Include a role when it changes the standard of work.

## Common problems

| Symptom | Cause | Fix |
|---|---|---|
| Generic results | Only "make it great", no standard or background | Say who it is for, in what situation, to what standard |
| Format changes every time | No deliverable specified | State the format, or show what it should look like |
| Does exactly what was forbidden | Only a list of "don't"s | Say what to do instead; give the reason for any prohibition that stays |
| Changes things nobody asked to change | No scope | "Change only what serves the goal; leave everything else as it is" |
| Never stops, or stops halfway | No definition of done or stopping point | "Verify X before reporting success. If blocked, try safe alternatives and flag what remains unresolved" |
| Makes things up | Not told to read first | "Read the material before answering; mark anything without support" |
| Applies a rule where it does not fit | All caps, "MUST", "always", "if in doubt, do X" | Plain wording plus the specific situations where it applies |
| Requirements conflict | "Keep it short" and "the more detail the better" | Remove one, or say when each applies |

## Try the prompt

Use the intended setting when available. For example, try the guide below with a missing button name. A useful draft flags the gap and still explains the verified steps. If you only reviewed the wording, say so when it affects use.

## Before and after

**Before**
```
Make this product guide perfect. It should be professional and look great.
```

**After**
```
This is the setup guide for our scheduling app. Readers are new customers who
are not technical and will read it on their phone during their first day.

Rewrite it as a getting-started guide:
1. Open with two or three sentences on what they will be able to do by the end.
2. One section per task, in the order a new customer needs them. Each section
   starts with what the task is for, then numbered steps.
3. Keep every button name exactly as it appears in the app. Where the original
   guide is unclear, mark it "needs checking" rather than guessing.
4. End with a short "if something goes wrong" section using only problems the
   original guide mentions.

When done, tell me what you restructured and which parts need me to check.
```

Why: it adds the reader and the situation; replaces "professional" and "great" with how to open, how to write each section and how to end; rules out invention; and asks for a report that makes review easy.
