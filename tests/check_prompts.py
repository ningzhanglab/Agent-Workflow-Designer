"""Check offline instructions and the main final-review route."""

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
    # Preserve bookmarked routes, including their old numbers.
    for route in ("1. Improve a skill or repository", "2. Final check",
                  "3. When you only have an idea", "4. General purpose"):
        section = ready.partition("## " + route + "\n")[2].partition("\n## ")[0]
        if "](#copy-this-block)" not in section:
            raise ValueError(f"Missing offline route from {route}")

    blocks = re.findall(r"^```\n(.*?)^```$", ready, re.M | re.S)
    if len(blocks) != 1 or "## Copy this block\n\n```" not in ready:
        raise ValueError("Expected one copyable offline prompt")
    block = " ".join(blocks[0].split())
    for clause in (
        "Discuss by default", "Merge only on explicit instruction",
        "Reject automatic sending", "Read the full authorized original",
        "without the design chat", "Choose routine or delegated details within scope", "Leave files unchanged unless fixes are requested now",
        "Inspect what users receive", "Use a topic branch", "My task:",
    ):
        if block.count(clause) != 1:
            raise ValueError(f"Check offline prompt for {clause!r}")

    # Both entry points must carry the improvement questions.
    seek = " ".join(main.partition("**Seek the best result.**")[2].partition("**Final check.**")[0].split())
    for question in ("better solution", "deeper insight", "expertise or proven practice",
                     "outstanding practitioner", "gain worth the effort"):
        if question not in seek or question not in block:
            raise ValueError(f"Improvement question missing from an entry point: {question!r}")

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
    print("Goal, review boundary, offline routes and final-check links match expectations.")
