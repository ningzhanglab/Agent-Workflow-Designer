"""Check shared standalone instructions and the main final-review route."""

from pathlib import Path
import re

SKILL = Path(__file__).resolve().parents[1] / "agent-workflow-designer"


def check(main, ready):
    # Guard the direction and the repeat-review boundary even if all copies agree.
    goal = main.partition("## Goal\n")[2].partition("## Ground rules")[0]
    if ("take responsibility for routine choices" not in goal
            or "verify what they will actually receive" not in goal):
        raise ValueError("Check the skill goal and who owns verification")
    if "Leave files unchanged unless repairs are requested now." not in main:
        raise ValueError("Missing read-only boundary for repeat reviews")
    if "checklist with evidence per item" not in main:
        raise ValueError("Missing final checklist evidence")
    blocks = re.findall(r"^```\n(.*?)^```$", ready, re.M | re.S)
    if len(blocks) != 4:
        raise ValueError("Expected four standalone prompts")
    paragraphs = [
        [" ".join(p.split()) for p in block.split("\n\n")]
        for block in blocks
    ]

    # Each prompt must still work when copied on its own.
    shared = {
        "Discuss by default": range(4),
        "Reject automatic sending": range(4),
        "Read the full authorized original": range(4),
        "Identify what costs me effort": range(4),
        "Before delivery, consider": range(4),
        "For reusable skills": range(4),
        "For substantive plans": (0, 2, 3),
        "Infer what you can.": (0, 2, 3),
    }
    for start, indices in shared.items():
        versions = set()
        for index in indices:
            matches = [p for p in paragraphs[index] if p.startswith(start)]
            if len(matches) != 1:
                raise ValueError(f"Prompt {index + 1} needs one '{start}' paragraph")
            versions.update(matches)
        if len(versions) != 1:
            raise ValueError(f"Standalone prompts disagree on '{start}'")

    final = main.partition("**Final check.**")[2].partition("### 4.")[0]
    for target in (
        "references/review.md#test-the-criteria",
        "references/skill-repo.md#make-checks-work-without-the-design-conversation",
    ):
        if f"]({target})" not in final:
            raise ValueError(f"Missing direct final-check link to {target}")


if __name__ == "__main__":
    check(
        (SKILL / "SKILL.md").read_text(encoding="utf-8"),
        (SKILL / "references/ready-prompts.md").read_text(encoding="utf-8"),
    )
    print("Goal, review boundary, prompt paragraphs and final-check links match expectations.")
