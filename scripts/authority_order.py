#!/usr/bin/env python3
"""One order of authority, written the same way everywhere (KB review, 14 Nov 2026; gate hardened 14 Dec 2026).

The order is C-00 → C-47 → ADRs (C-64) → C-67. Every authority chain in FILES must keep those four in that
relative order, and every file in FILES must state at least one chain the gate can read.

Before 14 Dec the gate read one line at a time. A chain wrapped over two lines, or drawn top-down with ↓ (as in
C-57's "Constitutional Hierarchy" and C-67's hierarchy box), was never read, so a wrong order there passed. A file
that was missing crashed the gate with a traceback, and a file whose chain was reworded so no line matched passed
in silence. Now:
  · a chain is read across line breaks inside one paragraph or list item (a wrapped line);
  · a top-down chain (lines joined by a line that is only ↓) is read node by node;
  · a missing file is a failure that names the file;
  · a file with no readable chain is a failure (the order was reworded out of the gate's sight);
  · the arrows →, ->, ⟶, ⇒, =>, ➜ and the names ADRs / ADR / C-64 all count as the same order.

Usage: python3 scripts/authority_order.py [ROOT]     exit 0 = one order everywhere, 1 = not.
Tests: python3 -m unittest discover -s evals/tests -p 'authority_order_test.py'
"""
from __future__ import annotations

import os
import re
import sys

FILES = [
    "CLAUDE.md",
    "CONTRIBUTING.md",
    "knowledge-base/C-57___MASTER_CONTENTS_INDEX.md",
    "knowledge-base/C-67___SOURCE_OF_TRUTH_MATRIX.md",
    "architecture/PLATFORM_ARCHITECTURE.md",
]
ORDER = ["C-00", "C-47", "C-64", "C-67"]

ARROW = r"(?:→|->|⟶|⇒|=>|➜)"
ARROW_RE = re.compile(ARROW)
# A document named in a chain: C-NN (not the start of C-100), or the ADRs, which are C-64.
TOKEN_RE = re.compile(r"C-\d\d(?!\d)|\bADRs?(?![-\w])")
CHAIN_START_RE = re.compile(r"C-00\b[\s*`_)\]]*" + ARROW)
DOWN_RE = re.compile(r"^\s*(?:↓|⬇|\|\s*v|v)\s*$")
# A line that starts a new block in Markdown: heading, table row, list item, quote marker, fence, rule.
BLOCK_START_RE = re.compile(r"^\s*(?:#{1,6}\s|\||[-*+]\s|\d+[.)]\s|>|```|~~~|---\s*$)")
SENTENCE_END_RE = re.compile(r"[.!?؟](?:\s|$)")


def _token(text: str) -> str | None:
    m = TOKEN_RE.search(text)
    if not m:
        return None
    t = m.group(0)
    return "C-64" if t.startswith("ADR") else t


def _ordered(tokens: list[str]) -> list[str]:
    """The ORDER documents a chain names, in the order it names them, repeats folded."""
    seq: list[str] = []
    for t in tokens:
        if t in ORDER and (not seq or seq[-1] != t):
            seq.append(t)
    return seq


def _paragraphs(lines: list[str]) -> list[tuple[int, str]]:
    """(first line number, joined text) for each paragraph or list item; a wrapped line joins the one above it.
    Inside a fenced code block every line is its own unit (a box drawing is not prose)."""
    units: list[tuple[int, str]] = []
    cur: list[str] = []
    start = 0
    in_fence = False

    def flush() -> None:
        nonlocal cur
        if cur:
            units.append((start, " ".join(s.strip() for s in cur)))
        cur = []

    for i, line in enumerate(lines, 1):
        stripped = line.strip()
        if stripped.startswith("```") or stripped.startswith("~~~"):
            flush()
            in_fence = not in_fence
            continue
        if in_fence:
            if stripped:
                units.append((i, stripped))
            continue
        if not stripped:
            flush()
            continue
        if BLOCK_START_RE.match(line) or line.lstrip().startswith("|"):
            flush()
            start = i
            cur = [line]
            if line.lstrip().startswith("|"):  # a table row never wraps into the next row
                flush()
            continue
        if not cur:
            start = i
        cur.append(line)
    flush()
    return units


def across_chains(lines: list[str]) -> list[tuple[int, list[str], str]]:
    """Chains written across: C-00 → … , possibly wrapped over lines. (line, ORDER docs named, text)."""
    found = []
    for line_no, text in _paragraphs(lines):
        for m in CHAIN_START_RE.finditer(text):
            rest = text[m.start():]
            segments = ARROW_RE.split(rest)
            tokens = []
            for seg in segments:
                t = _token(seg)
                if t:
                    tokens.append(t)
                if SENTENCE_END_RE.search(seg):  # the sentence (and the chain) ends in this node
                    break
            found.append((line_no, tokens, rest))
    return found


def down_chains(lines: list[str]) -> list[tuple[int, list[str], str]]:
    """Chains written top-down: nodes joined by lines that are only ↓. A node is a run of lines (a name, then
    perhaps a note under it); the document it names is read from its first line. (first line, docs, text)."""
    def boundary(k: int) -> bool:
        s = lines[k].strip()
        return not s or s.startswith("```") or s.startswith("~~~") or bool(DOWN_RE.match(lines[k]))

    found = []
    n = len(lines)
    i = 0
    while i < n:
        if boundary(i):
            i += 1
            continue
        start = i
        nodes: list[str] = []
        while True:
            nodes.append(lines[i])
            k = i
            while k < n and not boundary(k):
                k += 1
            # the next node, if this one is followed by exactly one ↓ line and then a line of text
            if k + 1 < n and DOWN_RE.match(lines[k]) and not boundary(k + 1):
                i = k + 1
                continue
            break
        if len(nodes) >= 2:
            tokens = [t for t in (_token(nd) for nd in nodes) if t]
            found.append((start + 1, tokens, " ↓ ".join(nd.strip() for nd in nodes)))
        i = max(k, i + 1)
    return found


def check_text(name: str, text: str) -> tuple[list[str], int]:
    """Problems in one file, and how many chains naming at least two of ORDER it holds."""
    lines = text.split("\n")
    bad: list[str] = []
    read = 0
    for kind, chains in (("across", across_chains(lines)), ("top-down", down_chains(lines))):
        for line_no, tokens, chain in chains:
            seq = _ordered(tokens)
            if len(seq) < 2:
                continue  # a range of numbers (C-00→C-02) or a chain about something else
            read += 1
            expect = [t for t in ORDER if t in seq]
            # From the Constitution to the ADRs or C-67 without the Kernel is a different order, not a shorter one.
            skips_kernel = seq[0] == "C-00" and "C-47" not in seq
            if seq != expect or skips_kernel:
                bad.append(f"{name}:{line_no} ({kind}): {' → '.join(seq)} — {chain.strip()[:100]}")
    return bad, read


def check(root: str, files: list[str] = FILES) -> list[str]:
    problems: list[str] = []
    for f in files:
        path = os.path.join(root, f)
        if not os.path.isfile(path):
            problems.append(f"{f}: missing — the order cannot be checked in a file that is not there")
            continue
        with open(path, encoding="utf-8") as fh:
            bad, read = check_text(f, fh.read())
        problems.extend(bad)
        if read == 0:
            problems.append(f"{f}: no authority chain the gate can read (C-00 → C-47 → ADRs (C-64) → C-67) — "
                            "reworded, or removed")
    return problems


def main(argv: list[str]) -> int:
    root = argv[1] if len(argv) > 1 else "."
    problems = check(root)
    if problems:
        print("  ❌ Authority order differs from C-00 → C-47 → ADRs (C-64) → C-67, or cannot be read:")
        for p in problems:
            print("     " + p)
        return 1
    print(f"  ✅ One authority order across {len(FILES)} files (wrapped and top-down chains included)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
