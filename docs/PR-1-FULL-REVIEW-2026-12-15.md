# Rotation v0.2.0-rc.1 — full PR review and remediation record

**Review date:** 15 December 2026  
**Repository:** `enuminous/Rotation`  
**Pull request:** [#1 — Prepare v0.2.0 RC: SB-ROT-001 audit remediation](https://github.com/enuminous/Rotation/pull/1)  
**Review branch:** `release/rot-v0.2.0-audit-remediation`  
**Reviewed baseline:** `f79a728ce9123becc3c4646a7a821d5bce75633e`  
**Review disposition:** **CONDITIONAL — DO NOT MINT DOI YET**

## 1. Executive result

The PR contains substantive and appropriately scoped remediation of the SB-ROT-001 findings. The inspected ROT-004 and ROT-005 scripts now calculate the projected-curvature scalar from a direct four-dimensional Riemann contraction and independently constructed projected velocity-gradient terms, rather than reconstructing it from the Gauss scalar equation and substituting it back. The browser, CSV, provenance, defensive-input, notation, and license changes are also present.

The original PR head had a successful GitHub Actions run (run 48836051470). Additional hardening was committed during this review:
- evidence validation now raises explicit validation errors rather than relying on Python `assert`, so checks remain active under optimized execution;
- the source-type vocabulary no longer contains a duplicate entry;
- Markdown hygiene now accepts CRLF line endings and leading-tab code indentation while still rejecting embedded tabs, backspaces, form-feeds, and bare carriage returns;
- regression tests cover those cases and unknown source types;
- README wording now distinguishes the author's direct projected-curvature calculations from the auditor's separately attributed independent calculations.

The review commits are on the PR branch. The final review head `def4620ee75523cca36cfce6c95749ab16fb0a4f` passed GitHub Actions run `49686516473` (all four jobs succeeded).

## 2. Review findings

### 2.1 ROT-MATH-01 — circular Gauss check

**Finding:** The baseline verification path was circular, as recorded by SB-ROT-001.

**Review of remediation:** The revised ROT-004 and ROT-005 scripts construct Christoffel symbols, contract the four-dimensional Riemann tensor with the spatial projector, independently construct the projected velocity-gradient tensor, and form the projected-connection scalar. The Gauss scalar relation is then checked against that result. The scripts include perturbation-sensitivity checks for expansion, shear, and vorticity.

**Disposition:** IMPLEMENTED IN AUTHOR CODE; CI PASS on the original PR head. This is not an external independent re-review of the derivation. Keep the SB-ROT-001 auditor's independent results separately attributed.

### 2.2 ROT-WEB-01 and ROT-WEB-03 — browser safety and interface

**Finding:** Null active-element handling, unsafe source protocols, evidence relevance display, rotor dial labels, and CSV field consistency required repair.

**Review of remediation:** The browser code uses optional chaining for active-element access, only renders HTTPS source links, exposes relevance, corrects the Spin(3) dial direction/axis labels, and emits a consistent eight-column CSV header/data schema. The smoke tests exercise six modes, null focus, input focus, unsafe source URLs, and CSV exports.

**Disposition:** IMPLEMENTED IN AUTHOR CODE; original PR CI passed. This is a DOM smoke test, not a complete browser, accessibility, or security assessment.

### 2.3 ROT-WEB-02 — documentation links and deployment

**Finding:** Relative Markdown links did not provide reliable documentation navigation from the deployed page.

**Review of remediation:** The changed page and model links use stable GitHub blob URLs, and the smoke test rejects relative Markdown documentation links.

**Disposition:** SOURCE FIX IMPLEMENTED. A live Pages/browser inspection was not completed in this review. Confirm deployed page navigation and all six source links manually before release.

### 2.4 ROT-DATA-01 and ROT-DATA-02 — evidence provenance and schema

**Finding:** Internal repository calculations had been classified as independent source-level research, and the allowed source-type vocabulary was not enforced.

**Review of remediation:** Internal ROT reports are now typed as `internal_reproducible_computation`; the source policy distinguishes author-computed work from external audit work. Registry validation checks source types and citation integrity.

**Additional fix in this review:** Removed the duplicate `formal_source` vocabulary entry and replaced validation assertions with explicit `ValueError` checks. Added regression coverage for unknown source types and normal Python assertion-disabled operation.

**Disposition:** IMPLEMENTED IN AUTHOR CODE; new CI result pending at time this record was prepared.

### 2.5 ROT-MATH-02 — ROT-011 supersession boundary

**Finding:** Earlier scalar/Maxwell exclusions needed to be marked as subsumed within ROT-011's stated matter class on the same fixed geometry and at `Lambda=0`.

**Review of remediation:** The README, scalar-fields documentation, ROT-011 report, and manuscript corrigendum now describe the bounded supersession and retain earlier results as historical certificates.

**Disposition:** DOCUMENTATION IMPLEMENTED. Preserve the exclusions: positive scalar potentials, positive cosmological constant, nonminimal curvature couplings, higher-derivative theories, imperfect fluids, and different geometries remain outside the stated no-go.

### 2.6 ROT-MATH-03 — Gershgorin lower bound

**Finding:** The WEC sufficient bound used only the first spatial Gershgorin row.

**Review of remediation:** The revised calculation uses the minimum of zero and all three spatial Gershgorin lower bounds.

**Disposition:** IMPLEMENTED IN AUTHOR CODE; original PR symbolic CI passed.

### 2.7 ROT-CODE-01 and ROT-DOC-01 — input and text hygiene

**Finding:** Non-finite numeric inputs and Boolean-as-integer values needed explicit rejection; LaTeX control-byte corruption needed detection.

**Review of remediation:** Finite-value checks and strict Boolean/integer checks are present with regression tests. The manuscript notation corruption was repaired.

**Additional fix in this review:** The initial Markdown hygiene scanner treated every tab and every carriage return as corruption. That would reject legitimate leading-tab Markdown code indentation and CRLF files. The scanner now distinguishes leading indentation and CRLF from embedded tabs and bare carriage returns. Regression tests cover both accepted and rejected cases.

**Disposition:** IMPLEMENTED IN AUTHOR CODE; new CI result pending at time this record was prepared.

### 2.8 ROT-REPRO-01 — reproducibility

**Finding:** The release candidate needed one reproducible command covering unit tests, evidence validation, browser checks, and ROT-004–ROT-011 symbolic scripts.

**Review of remediation:** The Makefile `verify` target and GitHub Actions cover the stated suite, with SymPy pinned in the symbolic jobs. The workflow tests Python 3.10 and 3.12, JavaScript syntax, browser smoke tests, Gödel, and ROT-005–ROT-011.

**Disposition:** IMPLEMENTED. The original PR head passed run 48836051470. The latest review head requires its own completed green run.

### 2.9 ROT-LEGAL-01 — licensing

**Finding:** MIT software and CC BY 4.0 original research prose had been conflated in one license file.

**Review of remediation:** The repository now has a code `LICENSE` and separate `LICENSE-DOCS`. The CFF identifies the software license as MIT.

**Disposition:** STRUCTURALLY IMPLEMENTED. Before DOI deposit, ensure Zenodo's license selection and description clearly distinguish code from documentation and do not purport to license third-party materials.

### 2.10 ROT-BIB-01 — bibliographic metadata

**Finding:** Some source records needed corrected titles/authors and remaining publisher/Crossref verification.

**Review of remediation:** Several external source records now include author lists and one title correction. The remediation register still marks this item partial.

**Disposition:** OPEN — MANUAL WORK REQUIRED. The source registry still contains records without structured author fields, including external sources whose authors are named in their titles. Determine which records require author arrays for the intended citation/export format; verify title, author order, year, venue, volume/pages, and DOI against publisher/Crossref records. Do not guess missing authors.

## 3. Mathematical and scientific boundaries retained

The inspected scripts and documents correctly preserve the following distinctions:

- ROT-004's Gödel case is a classical exact GR control, not a model of the observed universe.
- ROT-005 defines an exact metric and its effective Einstein source; it does not derive a microphysical matter action for that source.
- The WEC bound is a sufficient bound for the specified fixed metric and frame calculation; it is not a general theorem about all rotating spacetimes.
- ROT-011 is a conditional SEC obstruction for the single ROT-005 geometry, `Lambda=0`, and the explicitly named positive-kinetic canonical Proca, Maxwell, and massless real-scalar source class. It is not a general Proca no-go.
- The timelike vector `(1,0,1/10,0)` has norm `-99/100`; it is a timelike witness, not a unit-normalized observer.
- The ME-056 relation remains a working hypothesis; no covariant matter action or Einstein-equation derivation is supplied.
- No held-out observational replication, universal cosmic rotation detection, or independent Lean-kernel replay is established.

No new mathematical theorem or observational result is claimed by this PR review.

## 4. Fixes committed during this review

1. `scripts/validate_evidence.py`: removed duplicate source type; replaced `assert`-based validation with explicit errors.
2. `scripts/check_text_hygiene.py`: accept CRLF and leading indentation; continue rejecting likely corrupted embedded control characters.
3. `tests/test_audit_regressions.py`: added tests for source-type rejection, validator operation, CRLF/indented code acceptance, and embedded corruption rejection.
4. `README.md`: clarified author-computed versus auditor-independent curvature calculations.

Review commits:
- `052429dfc72d5f4085877ff83bbe4078dc925c84`
- `6301868351dca69f81e4c389f20a2ee324c04cba`
- `116bce45f16133db3182aa684590dfac44ea4c3c`
- `f9b2934574248df76bd952d3db12f99e4efe66f0`
- `d6f7b04205773b007553d072c870335b96c492c0`

## 5. Remaining release gates

| Gate | Status | Required action |
|---|---|---|
| Original PR CI | PASS | Run 48836051470 passed on original head |
| CI on review commits | PASS | Run 49686516473 passed on final review head `def4620ee75523cca36cfce6c95749ab16fb0a4f` |
| External SB-ROT-001 re-review | NOT CONFIRMED | Obtain auditor response; do not imply approval |
| Live GitHub Pages/browser review | NOT COMPLETED | Inspect deployed page, links, keyboard behavior, and CSV downloads in a real browser |
| Bibliographic metadata | PARTIAL | Verify remaining publisher/Crossref fields and authors |
| Final manuscript/PDF | NOT CONFIRMED | Rebuild from the exact release commit and inspect output |
| Zenodo metadata | NOT PREPARED/APPROVED | Confirm creators/contributors, description, version, license, related identifiers, and files |
| Author release approval | PENDING | Matthew approves final manuscript and deposit metadata |
| Independent Lean replay | NOT DONE | Keep as a scientific limitation; do not imply formal replay |
| Held-out observational replication | NOT DONE | Keep as a scientific limitation; do not imply empirical validation |

## 6. Final recommendation

**Keep the PR open and the DOI on hold.** The code and documentation remediation is substantial, and the original PR head passed its CI suite. The review fixes improve the validation tooling itself. But a green CI run cannot close external review, live browser inspection, bibliography verification, final manuscript inspection, or author approval.

A software DOI may describe a reproducible research atlas and its bounded computational results. It must not imply physics peer review, independent Lean verification, observational validation, or detection of universal cosmic rotation.
