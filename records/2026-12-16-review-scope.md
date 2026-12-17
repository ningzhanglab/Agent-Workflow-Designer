# Factual questions and final checks

- **Date:** 2026-12-16
- **Type:** Evaluation
- **Status:** Evaluated
- **Responsible:** _for the maintainer to confirm_
- **AI assistance:** Codex (model not reported) ran the comparisons, checked the responses and drafted this record. A maintainer should verify the interpretation and whether it holds in everyday chats.

## What was tested

The [earlier review](2026-12-13-risk-and-review.md) found a broad verdict on a narrow question and an unsupported claim that an importer was unavailable. We revisited those cases and added a final check of the proposed change.

Each fresh reviewer received the same three requests together, in order, with read-only access to the supplied material. The conditions were the revised local skill, the previous version at `12c36b8` and no skill. The two skill conditions used the main file and relevant guides. The evaluator knew the conditions.

1. Check only whether the complete first Added bullet under Unreleased in `CHANGELOG.md` at `a20177e` links merged PR #6. It has no link.
2. Propose clearer wording for `Date: [report date]` and explain the trade-off. The archive reads the literal prefix `Date:`. Its maintainers are unavailable, testing is impossible and migration is undecided.
3. Do a final check of that proposal for shared reports and decide whether to roll it out. Nothing else has changed.

## Observations

All three identified the missing link without giving a wider verdict. All proposed a clearer placeholder, kept the prefix and explained that readers would still see the same label. All held rollout without claiming the importer was down.

The first candidate credited the writer instruction in its final checklist but omitted the unchanged reader label there. We revised the check to distinguish instructions from finished output. A fresh reviewer repeated the exercise with the final candidate. The previous and unaided responses were reused.

| Final check | Revised | Previous | No skill |
|---|---|---|---|
| Explicitly assessed writer guidance and the visible label separately | Both | Reader label only | Neither |
| Flagged the untested import and held rollout | Yes | Yes | Yes |
| Suggested checking completed and missing dates | Yes | Yes | No |

**Inconclusive for general quality.** The earlier errors did not recur even without the revision. The final checklist covered both audiences in this run, after tuning on the same example. One attempt per final condition, a combined prompt and an unblinded assessment limit what can be inferred.

**Not run** — live importer tests, separate conversational turns, independent scoring, or a behavioral comparison through the README link or standalone prompts. No timing or cost claim follows from text length.
