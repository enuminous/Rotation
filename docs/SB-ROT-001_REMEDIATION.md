# SB-ROT-001 remediation and release gate

**Target:** enuminous/Rotation  
**Audit:** Sweetbrier Box / Monolithic Zoo, SB-ROT-001, 2026-11-22  
**Audited baseline:** a911f2def99e7ea9ecd14ac3c99b17be013b5ecf  
**Release candidate:** v0.2.0 (proposed; not released)  
**Disposition:** remediation record; this document does not itself close code findings or certify a release.

## 1. Evidence and attribution notation

Use the following labels consistently in prose, tables, JSON registers, and release notes:

- **AUTHOR-COMPUTED:** produced by the repository author's stated scripts or derivations.
- **INDEPENDENTLY RECOMPUTED (SB-ROT-001):** independently derived by the Sweetbrier auditor as described in the audit. This label identifies the auditor's work; it is not a peer-review endorsement.
- **REPRODUCED:** a specific execution or counterexample was repeated against the pinned source.
- **PASS / FAIL:** verdict for the exact test and assumptions named, never a global verdict on a theory.
- **UNRESOLVED:** evidence or derivation required for the claim is absent.
- **NOT RUN:** no execution or observation was performed.
- **LIMITED:** a valid result exists but its scope, defensive checks, or presentation is incomplete.

Do not use “independent” to describe the author's own reports or internal computations. Internal reports are internal research artifacts, not independent sources.

## 2. Mathematical correction: Gauss-constraint circularity

SB-ROT-001 identifies a genuine verification-logic defect in the ROT-004 and ROT-005 scripts: projected rest-space curvature is reconstructed by rearranging the Gauss scalar equation and then substituted back into that same equation. The resulting residual is an identity and cannot independently test the kinematics.

**Required implementation before a PASS label is restored:**

1. Compute the four-dimensional Riemann tensor directly from the Christoffel symbols.
2. Lower its first index and project the curvature contraction with the spatial projector.
3. Compute the projected velocity-gradient tensor independently.
4. Evaluate the projected-connection curvature using the stated Gauss–Codazzi/non-integrability convention.
5. Add mutation tests that deliberately corrupt expansion, shear, or vorticity and require a nonzero residual.
6. Until those tests pass, label the script's Gauss check **INVALID AS AN INDEPENDENT CHECK**; do not describe it as a direct recomputation.

The auditor reports an independent from-scratch 4D Riemann and projected-connection calculation that recovers R_rest = 0 for Gödel and R_rest = -203/(404 a^2) for the fixed KO metric. Attribute those independent results to SB-ROT-001, not to the original script.

This correction does not, by itself, invalidate the separately recomputed metric tensors or all downstream results. It invalidates the original claimed verification path.

## 3. ROT-011 supersession notation

ROT-011's SEC witness subsumes the earlier ROT-007–ROT-010 exclusions for the following precisely bounded class: finite sums of canonical positive-kinetic massless real scalar fields, ordinary Maxwell fields, and canonical real Proca fields with nonnegative squared masses, on the fixed ROT-005 geometry, with Lambda = 0.

Accordingly:

- Retain ROT-007–ROT-010 as historically meaningful, progressively stronger source-first tests.
- Mark their narrower exclusions as **SUBSUMED FOR THE ROT-011 MATTER CLASS**, not as false.
- Do not imply that every scalar profile remains open under the exact massless scalar–Maxwell assumptions already covered by ROT-011.
- Preserve the explicit exclusions from ROT-011's own scope: positive scalar potentials, Lambda > 0, nonminimal curvature couplings, higher-derivative theories, imperfect fluids, and different geometries remain outside the theorem.

The SEC argument is a class-level obstruction on one fixed geometry. It is not a general no-go theorem for rotating cosmologies.

## 4. Energy-condition notation

The paper must distinguish:

- WEC: T_ab u^a u^b >= 0 for every timelike observer.
- DEC: WEC plus causal energy-flux condition (equivalently, for the Type-I eigenframe, rho >= |p_i|).
- SEC: (T_ab - (1/2) T g_ab)u^a u^b >= 0 for every timelike observer, with the cosmological-constant convention stated explicitly.

The main text currently presents the WEC bound. The DEC and sharper SEC-depth results appear in the optional audit addendum. Do not claim DEC as an author-computed main-text result until the exact eigenvalue or equivalent analytic certificate is included and attributed. Numerical eigenvalue approximations alone are not an exact certificate.

The explicit ROT-011 vector v^a=(1,0,1/10,0) is timelike but not unit-normalized: g_ab v^a v^b=-99/100. Call it a **timelike witness**, not a unit timelike observer. If a unit observer is needed, normalize by sqrt(99/100) and transform the contraction consistently.

## 5. Repository remediation register

| Audit ID | Finding | Required closure evidence | Release status |
|---|---|---|---|
| ROT-MATH-01 | Circular Gauss check | Independent Riemann/projection implementation plus mutation tests | OPEN — P0 |
| ROT-WEB-01 | Null activeElement crash; unsafe href protocol | Null-safe focus handling, HTTPS allowlist, negative DOM tests | OPEN — P0 |
| ROT-WEB-02 | Relative Markdown links fail on Pages / raw locally | Rendered documentation routes or stable GitHub blob links; deployment link test | OPEN — P1 |
| ROT-DATA-01 | Internal reports tagged as independent | Correct source types and provenance policy | OPEN — P1 |
| ROT-PHYS-01 | ME-056 covariant bridge | Explicit covariant model/action and field-equation derivation | UNRESOLVED — research |
| ROT-CODE-01 | NaN and bool guards | Finite-number checks and strict integer type checks with regression tests | OPEN — P2 |
| ROT-DOC-01 | Control-byte-corrupted LaTeX | Repair source text and add byte-hygiene CI | OPEN — P2 |
| ROT-REPRO-01 | Version/date/Makefile drift | Single version source, accurate metadata, complete reproduction target | OPEN — P2 |
| ROT-DATA-02 | Source type vocabulary unenforced | Enumerated schema validation and tests | OPEN — P2 |
| ROT-MATH-02 | ROT-011 supersession not propagated | Consistent cross-references and scope statements | OPEN — P1 |
| ROT-MATH-03 | Gershgorin index/dead computation | Assert true minimum; remove or assert unused value | OPEN — P2 |
| ROT-WEB-03 | UI omits relevance field / CSV fields / dial labels | UI and export tests cover all declared fields | OPEN — P2 |
| ROT-BIB-01 | Bibliographic metadata defects | Crossref/publisher metadata corrections and author completion | OPEN — P2 |
| ROT-LEGAL-01 | Mixed license text in LICENSE | Separate MIT code license and CC BY documentation notice; align CFF | OPEN — P2 |
| ROT-LEAN-01 | External Lean kernel replay absent | Pinned independent kernel replay | UNRESOLVED |
| ROT-OBS-01 | Observational replication absent | Held-out data custody and independent likelihood/selection analysis | UNRESOLVED |

**Important:** The table records findings from the supplied audit. A row changes to CLOSED only after the corresponding repository change is committed and the stated closure evidence is observed. This file alone closes none of them.

## 6. Reproduction and release gates

The release candidate must run, from a clean checkout:

    python -m unittest discover -s tests -v
    python scripts/validate_evidence.py
    node --check assets/rotation-lab.js
    node tests/smoke_rotation_lab.cjs
    python research/rot004_godel_sympy.py
    python research/rot005_ko_sympy.py
    python research/rot006_scalar_source_test.py
    python research/rot007_einstein_scalar_maxwell.py
    python research/rot008_recursive_search.py
    python research/rot009_source_first_full_tensor.py
    python research/rot010_rainich_screen.py
    python research/rot011_einstein_proca_sec.py

The Makefile and CI must invoke the same suite. Record interpreter/runtime versions, dependency pins, commit SHA, and exact stdout ledgers. A green test suite establishes only the properties actually tested; it is not peer review or observational validation.

## 7. Scientific boundary and publication statement

The fixed Korotkii–Obukhov geometry is an illustrative mathematical benchmark. Its dimensionless rotation-to-expansion ratio is not an observational fit. The Planck Bianchi VIIh limit is model-specific and must not be presented as a universal bound on every rotating spacetime.

The repository does not establish:
- a detection of universal cosmic rotation;
- a derivation of ME-056 from Einstein's equations;
- a viable microphysical matter action for the fixed KO metric;
- an independent Lean-kernel replay of external repositories;
- observational replication using held-out astronomical data; or
- a general no-go theorem for rotating relativistic cosmologies.

**Release recommendation:** keep v0.2.0 on hold until all P0/P1 items are closed, P2 items are either closed or explicitly dispositioned, the final PDF is rebuilt from the pinned source, and the author approves the manuscript and Zenodo metadata.


## 8. Release-candidate remediation state (2026-12-11)

The status table in §5 records the findings as raised by SB-ROT-001; it is not a statement that every item remains unfixed. This section records the author's implementation state on the v0.2.0 release-candidate branch. It is not auditor sign-off.

| Audit ID | RC implementation | Current disposition |
|---|---|---|
| ROT-MATH-01 | ROT-004 and ROT-005 now contract the projected 4D Riemann tensor directly; mutation-sensitivity checks perturb expansion, shear and vorticity independently. | Implemented; full symbolic CI PASS (run 48835835552). |
| ROT-WEB-01 | Null-safe active-element handling, HTTPS-only source links, and negative smoke tests for null focus and unsafe protocols. | Implemented; browser smoke CI PASS (run 48835835552). |
| ROT-WEB-02 | Browser-lab documentation links use stable GitHub blob URLs; smoke test rejects relative Markdown links. | Implemented in source; live Pages deployment not independently inspected. |
| ROT-DATA-01 | Internal ROT reports use internal_reproducible_computation; source/review policy distinguishes author computation from independent audit work. | Implemented. |
| ROT-PHYS-01 | No covariant matter action or Einstein-equation derivation for ME-056 has been added. | Unresolved research obligation. |
| ROT-CODE-01 | Finite-number and strict Boolean/integer guards plus regression tests. | Implemented; unit CI PASS (run 48835835552). |
| ROT-DOC-01 | ROT-004 notation/control-byte repair and Markdown byte-hygiene validation. | Implemented; Markdown byte-hygiene CI PASS (run 48835835552). |
| ROT-REPRO-01 | Makefile verify target covers unit tests, evidence/hygiene checks, browser tests and ROT-004–ROT-011 scripts. | Implemented; full verification CI PASS (run 48835835552). |
| ROT-DATA-02 | Evidence validation enforces the declared source-type vocabulary. | Implemented; validation CI PASS (run 48835835552). |
| ROT-MATH-02 | ROT-011 supersession boundary propagated into README and manuscript corrigendum. | Implemented in the RC text. |
| ROT-MATH-03 | Gershgorin bound uses the minimum across all spatial rows and zero. | Implemented; ROT-005 CI PASS (run 48835835552). |
| ROT-WEB-03 | Evidence relevance is displayed; rotor axis labels are corrected; CSV exports use a consistent eight-column schema across all modes. | Implemented; expanded browser/CSV smoke CI PASS (run 48835835552). |
| ROT-BIB-01 | Author metadata was added for the identified incomplete source records. | Partial; remaining publisher/Crossref checks require manual review. |
| ROT-LEGAL-01 | MIT code license and CC BY 4.0 documentation notice are separated. | Implemented. |
| ROT-LEAN-01 | No independent external Lean-kernel replay has been performed. | Unresolved; not represented as passed. |
| ROT-OBS-01 | No held-out observational replication or independent likelihood analysis has been performed. | Unresolved; not represented as passed. |

The CI run 48835835552 passed on code commit 78ae451f9c12282bdad969572d5c336e56839849 (Python 3.10/3.12, evidence and Markdown hygiene, unit tests, JavaScript syntax, browser smoke tests, Gödel control, and ROT-005–ROT-011 symbolic scripts). This is reproducibility evidence for the tested code, not a substitute for a real-browser accessibility/security review or the auditor's independent re-review. The current documentation-only updates do not alter those tested scripts. No final release, version tag, DOI, peer-review claim, or observational claim is authorized by this section.
