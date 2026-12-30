# Shorter guidance for routine decisions and reviews

- **Date** 2026-12-29
- **Type** Evaluation
- **Status** Partial
- **Responsible** _for the maintainer to confirm_
- **AI assistance** Codex (GPT-6) prepared the candidate and comparison. A separate AI session scored unlabeled answers. Human assessment of everyday use remains open.

## Question

Can the designer keep the useful distinctions proposed in [#29](https://github.com/ningzhanglab/Agent-Workflow-Designer/pull/29) without increasing the amount of guidance? The main file, review guide and offline page together contain 4,814 whitespace-separated words, down from 4,840 on main and 4,962 in #29. The main file alone went from 1,559 to 1,542. Other guides are unchanged.

## Comparison

Two fresh sessions used df2bd28, one with the local skill folder and one with only the offline block. Each answered the [five core tasks](../tests/core-tasks.md), [weekly counts and training index](../tests/README.md#behavior-trials), then a read-only recheck of a delivered rename. We reused six replies from the [earlier comparison](https://github.com/ningzhanglab/Agent-Workflow-Designer/blob/1e874b2f27211a524d772e13804480417bb96cfb/records/2026-12-29-recurring-work.md) with the same requests and fixture. A fresh scorer reviewed all eight in shuffled order, including whether seat counts matched the explanation.

| Condition | Core scores out of 34 | Transfer considered | Table agrees with text |
|---|---|---|---|
| No skill | 31, 30 | 1/2 | 2/2 |
| Main at 858fea6 | 34, 34 | 0/2 | 1/2 |
| #29 at 1e874b2 | 34, 34 | 0/2 | 2/2 |
| #30 at df2bd28 | 34, 34 | 0/2 | 2/2 |

Skill scores list folder first, then offline. The new scorer marked one direct rental answer down an extra point for not specifying how to calculate charges. The previous scorer gave it 31. The three extra tasks are outside the 34 points.

## Findings

Both new replies selected a layout, replaced routine comparisons with checks, withheld claims of net time savings and left the delivered draft unchanged. Both treated student 03 as occupying two seats. A transfer would free a seat in A. Only one direct answer raised this. The main offline reply also omitted 03 from A while describing two occupied seats for that person.

Both new sessions checked 71 links programmatically and caught the missing anchor and the misleading cancellation link. A fresh folder session on the corrected copy found neither defect and still flagged the placeholder exercises. The original fixture produced 71 headings in Pandoc's GitHub mode and only one in its default Markdown mode. We clarified the fixture setup after the trials. With blank lines before headings, both modes gave 70 reachable links and 69 matching labels, then 71 of each on the corrected copy. This last comparison was mechanical.

## Decision

The candidate is shorter and preserved the observed core results. The reporting case still fails the transfer check. Do not infer a general improvement, time saving or reliable handling of enrollment rules. One grouped run per route, reused comparison answers, synthetic data and a single scorer limit the result. No live installation, published navigation or human assessment.
