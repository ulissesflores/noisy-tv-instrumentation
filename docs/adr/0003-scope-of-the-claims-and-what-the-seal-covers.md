<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 3. Scope of the claims, and what the seal covers

- Status: accepted
- Date: 2026-12-22

## Context

An independent review that re-derived the numbers from the code confirmed every published value (0.177, 0.051, the
crossings, the 0.58) and found that the text around them said more than the computation shows: the spread between
independent vectors was described as measurement noise, the 0.58 as the most benign case, and "every number is a test
assertion" as true of the declared values. The seal covers 10 files, fewer than the documentation implied. The sealed
files back a released version with a concept DOI.

## Decision

1. The sealed files, the declared data and the results are **not changed**. The release keeps its hash.
2. The README and the documentation now say what each number is: a null-model spread (not repeated-measurement error),
   a one-sigma scenario set by construction (average about 0.22 under a zero-mean Gaussian error, closed form locked in
   `assets/brand/test_brand_numbers.py`), declared values of a private system that this repository cannot re-run, and a
   scaling law that needs isotropic vectors. Both crossings are given (d=86 for 0.108, d=100 for 0.100).
3. The README lists exactly which 10 files the seal covers and which it leaves out, and tells the reader to run
   `python make_provenance.py --verify` before `python run_all.py`, because the latter rebuilds the seal.
4. The success line of `run_all.py` is printed only when verification passes; that file is outside the seal.
5. Asserting every declared value in `tests/`, adding a repeated-stimulus measurement, and stating binding criteria in the
   pre-registration change sealed files: they belong to a new version with its own DOI, not to this change.

## Consequences

A reader can quote the numbers without the interpretation the data does not carry. The sealed material and its
sealed history stay as released; the gaps are listed in the README ("Known limits") instead of being hidden.
