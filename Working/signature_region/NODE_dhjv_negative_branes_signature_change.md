# NODE_dhjv_negative_branes_signature_change

| Field | Content |
|---|---|
| **id** | `dhjv_negative_branes_signature_change` |
| **claim** | Dijkgraaf, Heidenreich, Jefferson, and Vafa, arXiv:1603.05665: an isolated negative brane is surrounded by a static bubble whose interior is an exotic string theory. The geometry is ordinary signature outside and exotic signature inside. Nucleation and expansion are not constructed. |
| **source** | arXiv:1603.05665, ar5iv HTML fetched 2026-11-06, including §9 (abstract page offers the v2 HTML). Journal DOI 10.1007/JHEP02(2018)050, from the abstract page. The journal PDF was not opened. |
| **type** | literature |
| **assumes** | Negative branes. For the domain wall of §4.4, that the timelike compactification itself makes sense. Hull's exotic-signature theories, cited as Hull:1998ym. |
| **establishes** | Abstract: isolated negative branes dynamically generate a change in spacetime signature near their worldvolumes, and are related by dualities to a smooth M-theory geometry with closed timelike curves. §1 and §2: each negative brane is surrounded by a bubble in which the signature has changed; the interior may have no time direction or several. §3: the solution is a harmonic function \(H\); the metric is smooth at \(H = 0\); for \(H < 0\) the lift is M-theory on a time-like circle with signature (10,0) inside the bubble around a negative D0-brane. Table 3 caption: the exotic string theory inside the bubble, by brane type. §4.4: the singular interface \(x = 0\) is a signature-changing domain wall, sensible in type IIA because the M-theory metric is smooth, "provided that the timelike compactification itself makes sense." §8: geometric engineering, mirror symmetry, and Nekrasov calculus, "all three methods agree." §9.1, read this session: a constraint of the Craig–Weinstein type is discussed for the free field, and "it remains unproven whether a similar condition can be applied to an interacting theory." §9.2: pair creation of negative branes is raised; "it is nearly impossible to check," and "we will not attempt it in the present work." §9.5: "It remains possible that neither of these ideas is consistent, in which case we have added nothing." |
| **does not establish** | That negative branes exist. That the bubble nucleates or expands. §9.2 leaves pair creation uncomputed. That "dynamically" means time evolution. In §3 it means the sourced harmonic solution. That the interior is Lorentzian inside a Euclidean background. The fetched geometry is the reverse: ordinary signature outside, exotic signature inside, (10,0) for the D0 example. That this interface is the same object as a degenerate wall in classical 4D gravity. Here the interface is singular in the 10D description and smooth in the 11D lift. An arrow of time. That §9's open problems are settled. They are stated as open, and they are now read. |
| **status** | literature — static sourced solution; existence of the brane is open |
| **verified** | Cursor Main, 2026-11-06, from the ar5iv HTML, including §9. `verified: YES` for the sentences named above. An earlier fetch had truncated before §9; that limit does not apply to this node. The journal PDF was not opened. |

**Sub-claims, landed separately:**

| Sub-claim | This paper |
|---|---|
| A signature-changed region exists as a solution | Yes, conditional on negative branes |
| The source is the field equations | Yes, as a static harmonic function |
| Euclidean background with Lorentzian bubbles inside | No. Ordinary signature outside, exotic signature inside |
| Nucleation and expansion | Raised in §9.2 and not constructed |
| Wall | Singular at \(x = 0\) in 10D; smooth in the M-theory lift; proviso on the timelike compactification |
| Arrow of time | Not addressed in the sections read |

**Edges:** `speculative` → `hull_exotic_signatures` (cited as Hull:1998ym; the paper was not opened, so this is not a premise). `see` → `craig_weinstein` (§9.1 leaves the interacting case unproved and does not refute the linear result). `speculative` → `ellis_signature_change_walls` (a different object; the link records the refused identification). `speculative` → `gibbons_hartle_real_tunneling` (signature-change neighbourhood; the interfaces differ).
