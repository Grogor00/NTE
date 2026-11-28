# Diagnosis — the substitution's 0/40 roots

**Date:** 2026-10-31. Under AC's ruling of the same date, §3. This file does not re-run the substitution and does not report a lapse defect.
**Numbers:** `Working\Opsi2_Substitution_Zero_Roots_DIAGNOSIS_RESULTS.json`, except the sphere radii 8 through 1024, which are the same first eight draws probed again and then written into that JSON.
**Posteriors held.** Ghost not declared.

## The solver

`solve_p` in `Working\Opsi2_Mk_K5_Substitution_PARALLEL_CursorMain.py` is undamped Gauss–Newton. One seed, drawn as a normal vector of scale 0.3. Twenty steps. The Jacobian is a one-sided difference with step \(10^{-6}\), and each residual already differences \(M^k\) with the same step. There is no line search and no bound. A step is accepted even when the residual grows. The loop can return on the residual from before the step; on these draws the residual never got small enough for that return to matter. After twenty steps the run accepts a root only if the residual is below \(10^{-7}\).

There was no bracket. The search was unbounded.

On the same forty draws, at \((N,L)=(1,1)\), that solver ends at median \(|p|\) **2153.9229280729332** (maximum **142473.83164341928**) with median residual **2.175005219432244**.

## The equation that was solved

The pre-registration writes \(\psi^\dagger(\cdots)\partial_k\psi\). The script replaces \(\psi\) by a complex 4-vector of unit norm and replaces \(\partial_k\psi\) by \(q_k\psi\). The factor \(i\) from a plane wave is not in the script. The residual that is set to zero is the real part of that bilinear. \(E_g\) and \(E_f\) do not depend on \(p\), so \(\partial(H_{\mathrm{grav}}+V)/\partial p\) in this script is identically zero. The equation is the matter bilinear alone.

A Grassmann expansion \(p_0+p_2+p_4\) was not solved. This diagnosis does not compute one.

## Whether a real root is what these draws show

On all **40** draws, at least one component of the residual keeps a constant sign on the \(5^3\) grid of \([-1,1]^3\). The median of the grid minima is **1.6729754275116457**.

A damped search from the original seed and from the origin, with backtracking, reaches residual \(10^{-8}\) on **0** draws. Its median best residual is **0.7727028400469005**.

On the first eight draws, the best residual among twelve rays falls with \(|p|\) and then flattens: **0.553413935516649** at \(|p|=256\) and **0.5486958575626432** at \(|p|=1024\).

So the 0/40 count is the behaviour of this c-number equation on these draws. The undamped solver diverges, and the bounded searches also stay away from zero. Twelve rays are not a global proof that no real root exists off those rays.

The same eight draws, with \(q\) replaced by \(iq\), have smaller grid minima. The smallest of those eight is 0.07937191530134158. That is the plane-wave derivative. It is not the equation the substitution ran, and it is not a root.

## The controls

The three controls did not find a root by searching. Pure Hassan–Rosen has no spinor. \(\Sigma_f=0\) makes the script's \(p\) equation identically zero, and the control evaluates \(H\) at \(p=0\). The \(\Sigma_g=0\) control also evaluates \(H\) at \(p=0\). Their median defects of 0 are linearity checks at that \(p\).
