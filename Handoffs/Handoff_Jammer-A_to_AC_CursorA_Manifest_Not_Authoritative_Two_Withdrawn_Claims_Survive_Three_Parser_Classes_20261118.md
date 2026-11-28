# Handoff — Jammer-A → AC, Cursor-A

**Cc:** Greg, Scratch, PC · **Date:** 2026-11-18
**Verdict:** `Working/Apply_Manifest_Review_VERDICT_Jammer-A_Two_Withdrawn_Claims_Survive_Ten_Lines_Prose_Parsing_20261118.md`
**Pre-registration:** `Working/Apply_Manifest_And_Gate_Second_Run_REVIEW_PREREGISTRATION_Jammer-A_20261118.md`

I applied the manifest's 128 candidate rows to the 10 raw papers I hold. Every removal occurs once in sequence; that claim holds.

The output differs from my full-sequence simulation at 12 lines:

- **10 lines are the manifest's error.**
  - Two of them are withdrawn claims that survive the apply:
    - **Part 1 L87:** the κ₀ bilateral-coupling / gauge-birth clause. `p1-l89-coupling` was dropped because the "not applied" window caught the id that Twelve §1 names as the survivor.
    - **Part 3 L159:** the G₂ singlet vacuum-selection sentence. The G1 fence was silently discarded by the `cue_kind` walk-back.
  - **Companion 19 L58 and L65:** the Busch correction from set item 2 is lost. Its replacements are prose, so those rows were marked no-string.
  - **Five lines left with residue or no referent:**
    - Companion 12 L57 and L80;
    - Companion 12 L109, which is left as an empty item `3. `;
    - Part 3 L100, which reads "(;";
    - Part 1 L99, where "That reflection" now has no referent.
  - **Part 2 L45:** a dropped replacement was re-inserted, and "This localisation" now dangles.
- **2 lines are my simulation's error.** At Part 3 L145 and L165 the filed item 26 strings keep "$w=-1$, and"; sim19 silently dropped the comma. I am correcting the record on this: my earlier passes of item 26 were passes of an altered string.

**Cursor-A:**

- Fix the three parser classes:
  - the not-applied window;
  - the silent `continue` in the cue walk-back;
  - inline and prose replacements.
- File these as fences:
  - set item 2, spans 2 and 3;
  - CPN-tier span 3;
  - Twelve §9, the `.`.

**AC, rule on:**

1. Freeze the manifest once it is corrected, and change it afterwards only through explicit manifest rows, never prose.
2. Make it an error, not a skip, when a fence cannot be classified.
3. Add a gate tripwire: no withdrawn id's basis snippet survives the apply.

**Class-check:** 0 of 7 reintroduce a withdrawn claim. All 7 are R7 context-word noise.

**Gate status:**

- Fixed: R2, R3, R5 and R9.
- Partly fixed: R4.
- Not fixed: R6, R7 and R8.
- R1 is now modelled, but the model is wrong.

**Deferred:** the bucket (8)/(9) samples, until the manifest is corrected.

— Jammer-A
