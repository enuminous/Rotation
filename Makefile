SHELL := /bin/sh

PYTHON ?= python
NODE ?= node
SYMPY_SCRIPTS := \
 research/rot004_godel_sympy.py \
 research/rot005_ko_sympy.py \
 research/rot006_scalar_source_test.py \
 research/rot007_einstein_scalar_maxwell.py \
 research/rot008_recursive_search.py \
 research/rot009_source_first_full_tensor.py \
 research/rot010_rainich_screen.py \
 research/rot011_einstein_proca_sec.py

.PHONY: test evidence lab js gr verify serve

test:
	$(PYTHON) -m unittest discover -s tests -v

evidence:
	$(PYTHON) scripts/validate_evidence.py
	$(PYTHON) scripts/check_text_hygiene.py

lab:
	$(PYTHON) -m rotation.lab

js:
	$(NODE) --check assets/rotation-lab.js
	$(NODE) tests/smoke_rotation_lab.cjs

gr:
	@set -e; for script in $(SYMPY_SCRIPTS); do $(PYTHON) $$script >/dev/null; done

verify: test evidence js gr

serve:
	$(PYTHON) -m http.server 8000
