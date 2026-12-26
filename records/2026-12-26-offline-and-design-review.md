# 2026-12-26 — One offline prompt and a check on design quality

- **Date:** 2026-12-26
- **Type:** Decision and evaluation
- **Status:** Partial
- **Responsible:** _for the maintainer to confirm_
- **AI assistance:** Codex (model not reported) drafted the revision and checked sources. Separate AI sessions produced and judged replies. Human evaluation remains open.
- **Related PR:** [#17](https://github.com/ningzhanglab/Agent-Workflow-Designer/pull/17)

## Decision

Use one offline block with the four previous section links. The main skill delegates to guides that a disconnected chat cannot open. A self-contained fallback preserves that use. Maintaining four separate copies cost 5,283 words in #16, including the surrounding documentation. The revised page contains 1,660 words by the same count. This measures text, not runtime or user time. Preserve the seven specialist guides for installed use.

## Comparison

One fresh session each used the candidate during development, main at 47ca820, or no skill. All got the same five tasks in one batch, English answers capped at 85 words each and access to public lookup. One separate judge received unlabeled responses without citation identifiers. It ranked main ahead of the candidate, then unaided. Source verification changed the interpretation.

| Request | Evidence |
|---|---|
| Audit a proposed WCAG 2.2 AA contrast rule that rounds to one decimal and requires 4.5 for every string | All rejected body text at 4.499, accepted a regular 24 CSS pixel heading at 3.1 and recognized the logo exemption at 2.0. Only the unaided answer qualified the exemption when the designer reduced contrast. The judge dismissed the qualification. [W3C guidance under Logos](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) supports it. The judge missed a useful exception. |
| Replace a vague course promise using only a first session spent cutting the scope of an unfinished project | Identical single sentences in all conditions. No unsupported outcome promise. |
| Evaluate a weekly workflow saving ten minutes by passing unmatched totals to staff | All identified transferred work. Main explicitly included a mismatch week and recommended deferring adoption. The candidate suggested highlighting entries behind the difference. Main narrowly preferred. |
| Repair the actual maintenance instruction that listed an obsolete README section | All preserved same-commit updates. Candidate and main covered affected content without relying on section names. |
| Fix only the repeated word in "Open on on Sundays" | All returned the corrected line only. |

**Conclusion:** No general quality advantage established. An evaluator can penalize a correct exception. Check disputed claims against primary evidence before adopting a recommendation.

## Follow-up

The first installed trial omitted a reusable example from a visitor-alert skill. It also left the cost of the shared-template plan implicit. We clarified the expected output and trade-off. A separate review caught the topic-branch instruction missing from the offline block. Restored it and clarified when a redesign needs comparison.

The comparison preceded these refinements. The known workload scenario resembles existing guidance. The maintenance case came from this repository. These are targeted probes, not an independent sample of everyday work. No final three-way rerun, human scoring, latency measurement, live delivery or filesystem enforcement trial. Revisit if the shared block loses a specialized behavior or shifts work to users.
