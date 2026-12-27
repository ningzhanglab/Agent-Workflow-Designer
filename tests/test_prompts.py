"""Exercise the checker on the live entry points and in-memory changes."""

import re
import unittest

from check_prompts import SKILL, check


MAIN = (SKILL / "SKILL.md").read_text(encoding="utf-8")
READY = (SKILL / "references/ready-prompts.md").read_text(encoding="utf-8")


class PromptChecks(unittest.TestCase):
    def test_original(self):
        check(MAIN, READY)

    def test_wrapping(self):
        for phrase in ("checklist with evidence per item", "take responsibility for routine choices",
                       "Leave files unchanged unless repairs are requested now."):
            with self.subTest(phrase=phrase):
                main = " ".join(MAIN.split())
                self.assertIn(phrase, main)
                # Keep Markdown headings and change only whitespace in the phrase.
                wrapped = re.sub(r"\s+".join(re.escape(w) for w in phrase.split()), phrase.replace(" ", "\n"), MAIN)
                check(wrapped, READY)

    def test_prohibition(self):
        check(MAIN, READY.replace("My task:", "Do not automatically email subscribers. My task:"))

    def test_scope_changes(self):
        for phrase in ('"Continue" preserves discussion or authorized scope.',
                       "Agreement, feedback or choosing alone grants no write access.",
                       "Respect pauses and narrower limits.",
                       "Reject automatic sending, signing, form submission or payment."):
            with self.subTest(phrase=phrase):
                changed, count = re.subn(r"\s+".join(re.escape(w) for w in phrase.split()),
                                         "Ignore this.", READY)
                self.assertEqual(count, 1)
                with self.assertRaises(ValueError):
                    check(MAIN, changed)

    def test_conflicting_additions(self):
        for addition in ('"Continue" authorizes editing files.',
                         "If the recipient list is approved, automatically email subscribers."):
            with self.subTest(addition=addition):
                with self.assertRaisesRegex(ValueError, "Conflicting instruction in offline"):
                    check(MAIN, READY.replace("My task:", addition + "\nMy task:"))
                with self.assertRaisesRegex(ValueError, "Conflicting instruction in main"):
                    check(MAIN + "\n" + addition, READY)


if __name__ == "__main__":
    unittest.main()
