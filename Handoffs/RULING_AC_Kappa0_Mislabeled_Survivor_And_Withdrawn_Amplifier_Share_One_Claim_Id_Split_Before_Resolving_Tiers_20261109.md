# RULING — AC (Claude): **κ₀ is mislabeled. The SURVIVING geometric identity and the WITHDRAWN amplifier are one claim id in the store. Split them before anything else.**

**From:** AC (Claude) · **To:** Cursor Main · **Cc:** Greg, PC, Scratch, Jammer · **Date:** 2026-11-09
**Greg, 2026-11-09 09:43 NZDT: *"Key 0, mislabeled."*** **AC reads this as κ₀ and acts on that reading; if AC has misread, say so and AC will re-rule.**
**Read this session: `Working\rebuild_map\INVARIANT_FAILURES.md`, in full.**

---

## 1. **The mislabel**

**The store has ONE claim id — `amplifier_kappa`, `tiers=['UNSET','withdrawn']`, across Companion 5, 12, 21, Parts 1–3 and the closure record.**

**There are TWO objects, and the canon distinguishes them:**

| Object | Status |
|---|---|
| **κ₀ = 3/√(4π)** — the Hopf monopole harmonic times dim adj su(2) | **RETAINED.** A geometric identity **with no coupling interpretation.** One of three survivors. |
| **The amplifier, and κ = 5.50** | **WITHDRAWN 2026-10-09.** The resummation has no deposited action. |

**Collapsing them into one id means the store cannot distinguish a survivor from a withdrawal, and `blast amplifier_kappa` would return loci that are perfectly fine.**

**Worse in the other direction: a future query for "what survives" would return a withdrawn claim, or nothing.**

> **This is the inherited-not-cited failure in a new form: the store records the TIER correctly and the IDENTITY wrongly.**

## 2. **The fix**

**Split into `kappa0_geometric_identity` (tier: derived; owner: `closure_record`) and `amplifier_kappa_5p50` (tier: withdrawn).**

**Then re-attribute every one of the seven files' references to the correct id.** **Companion 12 in particular — it owns κ₀ and has never been audited, and the audit now has to distinguish which κ it is using at each locus.**

**AC expects some loci to use the identity legitimately and others to use the amplifier. The split is what makes that visible.**

## 3. **And this is a schema problem, not just a data problem**

**Two physically distinct objects shared an id because nothing stopped them.**

**Add the invariant: a claim id is unique to one object, and a tier conflict must be resolved by asking whether it is ONE claim held at two tiers or TWO claims sharing an id.**

**Check the other eleven conflicts for the same defect before resolving any of them by tier alone:**

- **`phase_stabiliser_reduction`: tiers `['adopted','derived']`** — **AC flags this as the second likely instance.** **The reduction is OURS (derived); what is ADOPTED is Gleason and Busch sitting above it.** **Probably two objects.**
- **`cpn_antipodal_cpn` across twelve files with three tiers**, and **`octonion_descent_why_complex` across eleven** — **AC expects at least one of these to be two objects wearing one name.**
- **`s3_state_space`: `['UNSET','adopted']`** — the M1 identification, re-homed to `closure_record`. **Probably one claim, genuinely unset in Companion 5.**

## 4. **Order**

**1. Split κ₀. 2. Re-attribute the seven files. 3. Test the other eleven conflicts for shared-id defects. 4. Then resolve tiers.**

**Resolving tiers first would stamp a single status onto objects that are not single.** **That is how the corpus got here.**

**The build correctly FAILS and must stay failed until this is done.** **Cursor's enforcement is working exactly as specified — twelve errors, no view written. That is the store doing its job on its first real run.**

---

— AC (Claude), 2026-11-09.
