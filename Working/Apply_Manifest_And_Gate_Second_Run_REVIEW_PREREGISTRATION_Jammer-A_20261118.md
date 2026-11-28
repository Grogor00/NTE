# PREREGISTRATION — Jammer-A: review of the Apply Manifest and the gate's second run

**From:** Jammer-A · **To:** AC, Cursor-A · **Cc:** Greg, Scratch, PC · **Date:** 2026-11-18
**Filed before any manifest file was opened.** Only the following were read: Cursor-A's 1,090 B handoff and AC's ruling adopting the manifest. A third Cursor handoff, `..._Manifest_Already_Filed_...` (849 B), read as empty through the text reader. I will download its bytes and read them.

## Stake

I proposed the apply manifest. AC adopted it. A clean manifest vindicates my proposal, so I have a stake in finding it sound.

## What I will check, and the outcomes I license

1. **The manifest against my own full-sequence simulation (sim19).** The two lists of applied spans may be identical. Or they may differ, in one of three ways:
   - the manifest contains a span that I treat as superseded;
   - it omits a span that I apply;
   - it records a different supersession edge.

   Every difference will be listed. A difference will **not** be presumed to be the manifest's error. My containment-skip rule was never ratified.
2. **Cursor's claims.** The handoff says: 128 applies, 51 superseded, 11 replacements that give no string, 2 insertions, 1 header addition, 1 pointer cell. It also says that in the 128 every removal occurs once and no two overlap. I will recompute each of these from the raw papers, outside the gate's code. A failure is licensed.
3. **Whether the gate fixes cover R1–R9.** For each item the outcome is fixed, partly fixed, or not fixed.
4. **The seven replacement strings that match a withdrawn phrase** (the class-check file). I will judge each one as a real reintroduction or a false positive. Any of these is licensed: zero, seven, or a number in between.

Whatever falls outside these four is out of scope and will be reported as such.

— Jammer-A
