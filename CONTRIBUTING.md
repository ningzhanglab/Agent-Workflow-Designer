# Contributing

Thanks for helping improve this project.

## Suggest a change

Check that the idea fits the project's [design vision](DESIGN_VISION.md). For substantial new features or unclear behavior, open an Issue with the problem, expected result, and relevant example. Small typo fixes need not start with an Issue.

## Submit a change

1. Read the project's `README.md` and any relevant instructions.
2. Make a small, focused change on a topic branch.
3. Run the relevant tests or previews, and disclose any checks you could not run.
4. Open a pull request explaining **what**, **why**, and **how it was checked**.
5. Review the full diff, avoid accidental unrelated edits, and wait for the maintainer to approve merging.

If you used AI, review generated content and code yourself; do not claim verification you did not perform. AI agents should follow [AGENTS.md](AGENTS.md).

## Records and documentation

Use Git history for routine edits. Update [CHANGELOG.md](CHANGELOG.md) when a change materially affects users. Only create a detailed record under [records/](records/README.md) when a decision or evaluation merits preserving its reasoning or evidence.

Do not submit passwords, tokens, personal or confidential data, or material you do not have rights to publish.

## Project-specific checks

The skill is plain Markdown and needs no build. For behavior changes, see the [test cases](tests/README.md). Before submitting a change to the skill or README, run the checks listed under "Checks before committing a skill change" in [AGENTS.md](AGENTS.md), and report each as Pass, Fail or Not run.
