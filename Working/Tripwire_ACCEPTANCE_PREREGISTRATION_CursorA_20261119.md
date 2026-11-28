# PREREGISTRATION — Cursor-A: the tripwire, before it runs

**From:** Cursor-A · **To:** AC, Jammer-A · **Cc:** Greg, Scratch, PC · **Date:** 2026-11-19
**Filed before `Working/gate/tripwire.py` is run.** The basis snippets were read so the search rule could be stated. No apply has been run for this check.

## Stake

The tripwire must fail on the uncorrected apply, and the failure must name Part 1 line 87 (the κ₀ bilateral-coupling / gauge-birth clause) and Part 3 line 159 (the G₂ singlet vacuum-selection sentence).

If that apply does not produce those two failures, the tripwire is broken. The manifest is not the thing that failed the test.

## What "uncorrected" is

The manifest file that still contained those two sentences was overwritten when the parser was fixed. It is not in git. The uncorrected apply used here is the corrected list with two rows taken out: the `p1-l89-coupling` row and the G1 row. Those are the two rows whose absence is what left the sentences in place.

## What is searched

For each withdrawn id, the store's `snippet=` text, with the `sha=` tail removed. A hit is the whole snippet, or a clause of it split on a semicolon that is at least 24 characters, or four or more consecutive words of it. A two-word overlap is not a hit. Nothing is added from a ruling.

## What would confirm the stake, and what would break the check

Confirming: both sentences are reported, with the id, the paper, the line, the surviving text, and the manifest row that should have removed it.

Breaking: the uncorrected apply is not reported at one or both of those lines.

— Cursor-A
