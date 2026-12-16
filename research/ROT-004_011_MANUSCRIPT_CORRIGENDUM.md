# ROT-004–ROT-011 manuscript corrigendum and notation guide

**For:** A Reproducible Computer-Algebra Source-Exclusion Hierarchy (ROT-004–ROT-011) on a Stably Causal Expanding–Rotating Korotkii–Obukhov Spacetime  
**Status:** editorial and scientific-scope instructions for the v0.2.0 working preprint; not a replacement for the source scripts.

## Required terminology corrections

1. Replace “unit-normalized causal vectors v^{hat a}=(1,beta), |beta|<=1” with “causal vectors normalized to unit time component.” They are not generally unit timelike vectors.
2. Refer to v^{hat a}=(1,0,1/10,0) in ROT-011 as an “explicit timelike witness.” Its norm is -99/100, not -1. Normalize it only when a unit-observer statement is required.
3. Define R_rest as the scalar curvature of the projected spatial connection. Because nonzero vorticity makes the orthogonal rest spaces nonintegrable, do not call it the scalar curvature of a global spatial hypersurface.
4. Distinguish the physical vorticity magnitude omega^2=(1/2)omega_ab omega^ab from rigid-body angular speed Omega, for which |curl v|=2|Omega|. State the normalization whenever ME-056 is compared with a vorticity scalar.
5. State the signature (-+++), kappa=8 pi G convention, and Lambda convention at the start of each independent derivation or table.

## Corrected verification language

The original ROT-004 and ROT-005 scripts compute the projected-curvature term by rearranging the Gauss constraint and then substitute it back into the same constraint. That residual is algebraically tautological and is **not an independent Gauss-constraint verification**.

SB-ROT-001 reports an independent four-dimensional Riemann/projected-connection calculation that recovers the stated projected-curvature values. Attribute that check to the external audit. Do not say the original script independently recomputes the Gauss constraint until a non-circular implementation and mutation test are committed.

## Corrected ROT-011 scope statement

ROT-011 excludes finite positive-kinetic sums of canonical massless real scalars, ordinary Maxwell fields, and canonical real Proca fields with nonnegative squared masses as sole sources of the fixed ROT-005 geometry at Lambda=0, using an explicit timelike SEC-violating witness.

Setting the Proca mass to zero includes Maxwell as a limiting case. The massless scalar–Maxwell subset therefore subsumes the narrower ROT-007–ROT-010 source classes on this same geometry. Retain those gates as historical and progressively stronger tests, but mark their narrower matter exclusions as subsumed within ROT-011's scope.

This conclusion does not cover positive scalar potentials, Lambda>0, nonminimal curvature couplings, higher-derivative theories, imperfect fluids, or different geometries.

## WEC, DEC, and SEC reporting

The WEC bound in the main ROT-005 calculation is an author-script result. The DEC and sharper SEC-eigenframe values in the SB-ROT-001 addendum are auditor-reported independent calculations. Include exact certificates or retain them as clearly attributed numerical diagnostics; do not silently promote decimal approximations to exact proofs.

## Provenance language

Use “author-computed” for the original scripts and “independently recomputed by the SB-ROT-001 auditor” for the audit's separate derivations. The audit's attestation is described as probabilistic_structural; it expressly disclaims formal physics peer review, external Lean kernel replay, and endorsement by the upstream author.

Do not label the author's own ROT004–011 reports as independent source-level research. They are internal reproducible computation artifacts.

## Acknowledgment/disclosure template

“An external read-only adversarial repository audit, SB-ROT-001 (22 November 2026), by the Sweetbrier Box / Monolithic Zoo process independently recomputed selected curvature and stress-tensor properties and identified verification-logic, browser-safety, provenance, and documentation defects. The audit is not formal physics peer review and does not constitute endorsement. Computational and drafting assistance: OpenAI GPT-6. All scientific claims remain subject to the stated assumptions, scripts, and limitations.”

Use this acknowledgment only after confirming permission and preferred attribution from the auditor. Do not imply that the auditor has approved this manuscript or its final revisions.
