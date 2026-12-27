# 2026-12-27 — Flexible methods and permission checks

- **Type:** Behavior change and verification
- **Status:** Partial
- **Responsible:** _for the maintainer to confirm_
- **AI assistance:** Codex (model not reported) prepared the change and checked simulated outputs from separate AI sessions. A person has yet to assess real use.
- **Related PR:** [#22](https://github.com/ningzhanglab/Agent-Workflow-Designer/pull/22)

## Decision

Keep approval limits explicit. Allow methods to vary when the evidence justifies a different workflow. A shared reviewer can rule out parallel work. Historical records may require an immutable copy alongside a live source. Revisit the guidance if it produces unnecessary steps or leaves decisions with the user that the agent could safely handle.

## Checks

The checker at 7ca310b rejected equivalent edits to general guidance but missed individual deletions of task expiry, separate Git actions and the local publication limit in both entry points. At 72ba0b5, the tests allow goal edits and synchronized paragraph changes, reject a one-sided paragraph change and catch all eight single-clause deletions including the merge restriction. The goal check alone establishes only that a goal exists.

Separate sessions used the skill folder and the offline block at 72ba0b5. Each handled the six new cases in [the trial table](../tests/README.md#behavior-trials) and a review after a completed local commit. Both scheduled the shared reviewer sequentially, preserved the signed receipt, caught the one-order discrepancy, distinguished stale proofs from required second prints, kept working callbacks and declined to carry write permission into a new review.

Two fresh sessions then used the respective booking instructions. Both stopped after a successful save, left a same-name booking untouched, isolated a newer conflicting change and prepared a retry for staff after confirmed failure.

These were grouped simulations with no live system. The print example also appears in the workflow guide. A full comparison with the previous version and unaided work was not run. No general quality or time savings claim follows.
