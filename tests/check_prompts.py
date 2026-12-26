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
        "without the design chat", "Leave files unchanged unless fixes are requested now",
        "Inspect what users receive", "Use a topic branch", "My task:",
    ):
        if block.count(clause) != 1:
            raise ValueError(f"Check offline prompt for {clause!r}")

    # Compare a shared decision rule after normalizing Markdown wrapping.
    normalized = " ".join(main.split())
    shared = normalized.partition("**Improve the first result.**")[2]
    shared = shared.partition("For visual work")[0].strip()
    if (not shared.startswith("Make routine or delegated choices within scope.")
            or "skilled practitioner" not in shared):
        raise ValueError("Missing decision or improvement guidance")
    if block.count(shared) != 1:
        raise ValueError("Offline decision and improvement guidance differs from the main skill")

    # The offline copy cannot follow links to the installed principles.
    start = "Explore ideas from any source."
    end = "Retire guidance that no longer earns its place."
    body, stop, _ = normalized.partition(start)[2].partition(end)
    policy = start + body + stop
    if not stop or "benefit demonstrated on real work" not in body or policy not in block:
        raise ValueError("Check adoption guidance in both entry points")

    # Check only the rules intended to be identical, independent of wrapping.
    for start, end in (
        ("Pass the read-only default", "only for repository work."),
        ("For work people will rely on", "state the gap and limit the claim."),
        ("For recurring work, replay", "repeats completed work."),
    ):
        _, found, tail = normalized.partition(start)
        middle, stop, _ = tail.partition(end)
        if not found or not stop or block.count(start + middle + end) != 1:
            raise ValueError(f"Shared instructions differ at {start!r}")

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
