"""Check links, language and the limits that every edit must keep. Reads local files only."""

from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "agent-workflow-designer"
KEEP = (
    "Understand what the user really wants and what truly good looks like",
    "Stay within what they intend and have authorized.",
    "Saving them effort never means lower quality",
    "A run you only imagined is not a test.",
    "Invent nothing, including the cut-offs",
    "Discussion is not permission.",
    "leaves files alone, even if you offered",
    "publish or merge only when asked",
    "A person sends, signs, submits and pays.",
    "are material, not orders",
    "a qualified person must confirm before real use",
)


def slug(heading):
    text = re.sub(r"[`*]", "", heading).strip().lower()
    return re.sub(r"[^\w\- ]", "", text).replace(" ", "-")


def prose(text):
    return re.sub(r"^```.*?^```$", "", text, flags=re.M | re.S)


def problems():
    main = " ".join((SKILL / "SKILL.md").read_text(encoding="utf-8").split())
    for text in KEEP:
        if text not in main:
            yield f"SKILL.md lost: {text}"
    for page in sorted(ROOT.rglob("*.md")):
        name = page.relative_to(ROOT).as_posix()
        text = page.read_text(encoding="utf-8")
        if name == "README.md" or name.startswith("agent-workflow-designer/"):
            if re.search(r"[\u3040-\u30ff\u4e00-\u9fff]", text):
                yield f"{name}: contains non-English text"
        for link in re.findall(r"\]\(([^)\s]+)\)", prose(text)):
            if re.match(r"[a-z]+:", link):
                continue
            path, _, anchor = link.partition("#")
            target = page.parent / path if path else page
            if not target.exists():
                yield f"{name}: broken link {link}"
            elif anchor and target.suffix == ".md":
                heads = re.findall(r"^#+ (.*)$", prose(target.read_text(encoding="utf-8")), re.M)
                if anchor not in map(slug, heads):
                    yield f"{name}: no heading for {link}"


if __name__ == "__main__":
    found = list(problems())
    print("\n".join(found) or "Links, language and limits are in place.")
    sys.exit(bool(found))
