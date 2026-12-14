"""Tests for scripts/authority_order.py — the one order of authority (C-00 → C-47 → ADRs (C-64) → C-67).

Owner review of #229 (14 Dec 2026): the gate read one line at a time. Each case below that is marked «was missed»
passed the one-line gate; each must fail now.
Run: python3 -m unittest discover -s evals/tests -p 'authority_order_test.py'
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "..", "scripts"))
import authority_order as ao  # noqa: E402

GOOD = "C-00 → C-47 → ADRs (C-64) → C-67 → Code\n"


def problems(text):
    bad, read = ao.check_text("doc.md", text)
    return bad, read


class AcrossOneLine(unittest.TestCase):
    def test_the_order_passes(self):
        self.assertEqual(problems(GOOD), ([], 1))

    def test_a_wrong_order_fails(self):
        bad, _ = problems("C-00 → C-67 → C-47 → ADRs\n")
        self.assertEqual(len(bad), 1)

    def test_skipping_the_kernel_fails(self):
        bad, _ = problems("C-00 → ADRs (C-64) → C-67\n")
        self.assertEqual(len(bad), 1)

    def test_a_range_of_numbers_is_not_a_chain(self):
        self.assertEqual(problems("Constitution (C-00→C-02) and the index (C-00 → C-135)\n"), ([], 0))


class AcrossWrappedLines(unittest.TestCase):
    """A chain wrapped over lines of one paragraph or list item (was missed)."""

    def test_wrapped_wrong_order_fails(self):
        text = "Conflicts resolve top-down: C-00 → C-47 →\nC-67 → ADRs (C-64)\n"
        bad, _ = problems(text)
        self.assertEqual(len(bad), 1, bad)

    def test_wrapped_inside_a_node_fails(self):
        text = "- **Authority:** C-00 → C-67 → ADRs\n  (C-64) → C-47\n"
        bad, _ = problems(text)
        self.assertEqual(len(bad), 1, bad)

    def test_wrapped_right_order_passes(self):
        text = "The order: C-00 → C-47 →\nADRs (C-64) →\nC-67 → Current State.\n"
        self.assertEqual(problems(text), ([], 1))

    def test_the_next_paragraph_is_not_part_of_the_chain(self):
        text = "C-00 → C-47 → C-64 → C-67\n\nLater: C-67 maps the facts; C-47 is the Kernel.\n"
        self.assertEqual(problems(text), ([], 1))

    def test_a_table_row_does_not_wrap_into_the_next(self):
        text = "| a | C-00 → C-47 → C-64 → C-67 |\n| b | C-67 → C-47 |\n"
        self.assertEqual(problems(text), ([], 1))


class TopDown(unittest.TestCase):
    """A chain drawn with ↓, as in C-57 and C-67 (was missed)."""

    def test_wrong_order_top_down_fails(self):
        text = "```\nC-00  Constitution\n  ↓\nC-67  Source of Truth\n  ↓\nC-47  Kernel\n  ↓\nADRs  (C-64: ADR-001 → ADR-014)\n```\n"
        bad, _ = problems(text)
        self.assertEqual(len(bad), 1, bad)
        self.assertIn("top-down", bad[0])

    def test_right_order_top_down_passes(self):
        text = "```\nC-00  Constitution\n  ↓\nC-47  Kernel\n  ↓\nADRs  (C-64: ADR-001 → ADR-014)\n  ↓\nC-67  Matrix\n  ↓\nCode\n```\n"
        bad, read = problems(text)
        self.assertEqual(bad, [])
        self.assertGreaterEqual(read, 1)

    def test_a_note_under_a_node_is_not_a_node(self):
        text = "```\nC-47 (Kernel)\n   note: ADRs live in C-64\n  ↓\nC-64 (ADRs)\n  ↓\nC-67\n```\n"
        self.assertEqual(problems(text)[0], [])

    def test_a_box_with_no_authority_documents_is_ignored(self):
        text = "```\nLayer 1\n  ↓\nLayer 2\n  ↓\nLayer 3\n```\n"
        self.assertEqual(problems(text), ([], 0))


class Wording(unittest.TestCase):
    """The same order in other words still counts; a chain reworded out of sight is a failure (was missed)."""

    def test_other_arrows_and_names_read_the_same(self):
        for text in ["C-00 -> C-47 -> ADR -> C-67\n", "**C-00** ⇒ **C-47** ⇒ C-64 ⇒ C-67\n",
                     "`C-00` → `C-47` (Kernel) → `C-64` → `C-67`\n", "C-00 ⟶ C-47 ⟶ ADRs ⟶ C-67\n"]:
            with self.subTest(text=text):
                self.assertEqual(problems(text), ([], 1))

    def test_other_arrows_in_a_wrong_order_fail(self):
        for text in ["C-00 -> C-64 -> C-47 -> C-67\n", "C-00 => C-47 => C-67 => ADRs\n"]:
            with self.subTest(text=text):
                self.assertEqual(len(problems(text)[0]), 1)

    def test_a_file_with_no_readable_chain_fails(self):
        with tempfile.TemporaryDirectory() as root:
            with open(os.path.join(root, "a.md"), "w", encoding="utf-8") as f:
                f.write("Authority: the Constitution first, then the Kernel, then the ADRs.\n")
            out = ao.check(root, ["a.md"])
            self.assertEqual(len(out), 1)
            self.assertIn("no authority chain", out[0])


class Files(unittest.TestCase):
    def test_a_missing_file_fails_and_is_named(self):
        with tempfile.TemporaryDirectory() as root:
            with open(os.path.join(root, "a.md"), "w", encoding="utf-8") as f:
                f.write(GOOD)
            out = ao.check(root, ["a.md", "gone.md"])
            self.assertEqual(out, ["gone.md: missing — the order cannot be checked in a file that is not there"])


if __name__ == "__main__":
    unittest.main()
