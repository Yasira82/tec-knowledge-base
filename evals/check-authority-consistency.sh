#!/bin/bash
# TEC Knowledge Base — Authority Hierarchy Consistency CI Gate
# Wrapper around scripts/ahv_engine.py that runs as a CI check.
#
# Authority: C-116 Authority Automation Constitution § 4 (Runtime Enforcement)
# Source:    C-67 Source of Truth Matrix
#
# Usage: bash evals/check-authority-consistency.sh
# Exit:   0 = pass, 1 = violations found

set -e

MANIFEST="manifests/dependency-graph.yaml"

echo "⚖️  TEC Knowledge Base — Authority Hierarchy Consistency"
echo "========================================================"

if [ ! -f "$MANIFEST" ]; then
  echo "❌ CDG manifest not found at $MANIFEST — this check cannot run, so it fails."
  echo "    Generate with: python3 scripts/07_build_cdg.py"
  exit 1
fi

# Run AHV engine; --strict treats warnings as errors
python3 scripts/ahv_engine.py \
  --manifest "$MANIFEST" \
  --format text \
  --severity error \
  --strict

# ahv_engine.py exits 0 (pass) or 1 (fail); we just propagate

# ── One order of authority, written the same way everywhere (KB review, 14 Nov 2026) ──
# Before: CLAUDE.md said C-00 → C-67 → ADRs; C-57 said C-00 → C-47 → C-67 → ADRs in one
# place and C-00 → C-47 → C-64 → C-67 in another; C-67 said C-00 → C-47 → C-64. An agent
# resolving a conflict picked whichever it read first. The order is C-00 → C-47 → ADRs
# (C-64) → C-67. scripts/authority_order.py reads every chain in the five files — on one
# line, wrapped over lines, or drawn top-down with ↓ — and fails on a wrong order, a missing
# file, or a file whose chain it can no longer read (owner review of #229, 14 Dec 2026).
# Its own tests run first, so a gate that stopped seeing a case fails here, not in silence.
python3 -m unittest discover -s evals/tests -p 'authority_order_test.py'
python3 scripts/authority_order.py .
