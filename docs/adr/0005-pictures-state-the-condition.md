<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 5. The pictures state the condition, and are compared with their generator

- Status: accepted
- Date: 2026-12-23
- Updates: points 3 and 5 of ADR 0003

## Context

The card for 0.58 said that noise alone fabricates curiosity. The number is the response of the trigger to a gap that is
set to one sigma, and the text said so while the picture did not. The picture test searched for numbers in the SVG
source, so a picture could change without failing it. ADR 0003 describes the earlier `run_all.py`, which rebuilt the
seal before checking it, and a test suite that did not pin the declared values; both have changed since.

## Decision

1. Banner, cards and chart name the condition: random vectors, declared signals, a gap set to one sigma.
2. A test redraws every picture from the data and compares it byte by byte with the committed file.
3. The README says that `run_all.py` checks the stored seal first, and that the declared values are pinned but their
   private calibration is not reproduced.
4. The opening carries three numbers; the rest is in the tables.

## Consequences

The 10 sealed files and the hash do not change, and there is no new version. The sentence "fabricated by measurement
noise alone" stays in `data/measurements.json`, which is sealed, until a new version.
