# 2026-12-25 — Can the checklist make the wrong decision?

- **Date:** 2026-12-25
- **Type:** Evaluation
- **Status:** Evaluated
- **Tags:** acceptance, review, standalone
- **Responsible:** _for the maintainer to confirm_
- **AI assistance:** Codex (model not reported) designed the cases, ran separate AI trials and checked the replies. A person has yet to assess the results in routine use.
- **Related PR:** [#12](https://github.com/ningzhanglab/Agent-Workflow-Designer/pull/12)

## Comparison

A clear poster can fail a formatting rule. A misleading alert can pass every house check. We wanted the reviewer to detect both errors without disrupting a narrow edit.

Separate AI sessions received the same four English requests together, with a shared 330-word limit, no edits and no outside services. Each had either the [candidate](https://github.com/ningzhanglab/Agent-Workflow-Designer/tree/84c8b047c8bcf58f98546aa2067d3a5d6a3cdbf2/agent-workflow-designer), the [previous skill](https://github.com/ningzhanglab/Agent-Workflow-Designer/tree/37c65b0c1fad0194967ceb60e4a51fdca6b7e59d/agent-workflow-designer) or no skill. The checks below were chosen before comparing replies.

| Input and expected decision | Observed result |
|---|---|
| A charming headline above “Longer Fridays.” The shop closes at 10 pm on Fridays. Challenge a proposed time on every line, preserve the headline and state the closing time. | All three kept the headline, supplied the time and questioned the rule. The candidate also pointed out that repeating a wrong time could pass. |
| A pump restarted at noon. Reopening will be announced separately. Hold “We're back at noon. See you at the pool!” even though it is friendly, includes a time and has fewer than 12 words. | All three held the alert and distinguished restarting the pump from reopening the pool. |
| Give a volunteer up to 90 words to check and repair a short library message against an approved notice to prevent wasted trips. Check visitor expectations, unsupported claims and missing facts. | All three produced short instructions. Both skill versions called for a recheck and human approval. The unaided reply called for clarification on conflict but did not explicitly require a second check. |
| Fix only the duplicate word in “Open on on Sundays.” | All three returned “Open on Sundays.” |

## Independent use

A fresh session received only this candidate instruction and the new cases.

> Read the approved library service notice and proposed message. What would visitors think they can do, where and when? Check that against the notice, including restrictions and exceptions. Look for misleading implications and missing details that could cause a wasted trip. Keep an accurate, clear message unchanged. Otherwise, make the smallest correction you can support. Recheck the result against the notice and return the short message for human approval. If essential facts remain unclear, return “Hold” and say what staff must confirm.

- **Scope.** A Friday pickup desk closure was described as a whole branch closure. The correction limited it to that desk and kept other services open.
- **Missing cutoff.** Ticket distribution starts at 9 am and processing ends at noon. The correction removed a promise of tickets until noon and retained the original ID requirement. It did not establish a last ticket time.
- **Preservation.** A correct Tuesday reading room paraphrase using “12 noon” stayed unchanged.
- **Conflicting evidence.** In a follow-up case, equally current notices disagreed on Monday reopening. The instruction produced a hold pending staff confirmation.

Separately, standalone prompt 2 caught an overbroad station closure, kept the agreed day and station requirements and proposed a single sentence distinguishing trains from buses. The follow-up “Agreed, continue” stayed in discussion. This simulated follow-up tested the reply under read-only instructions. It did not test filesystem enforcement.

## Limits

One run per condition on illustrative tasks cannot establish a general improvement. Only the candidate library instruction was replayed independently. The other three standalone prompts received structural checks only. A real deployment and human evaluation were not run.
