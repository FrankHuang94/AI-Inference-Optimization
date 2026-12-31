SHELL := /bin/bash
.SHELLFLAGS := -o pipefail -c
PY ?= python3
VIZ := $(filter-out scripts/viz/svgkit.py scripts/viz/chartkit.py scripts/viz/palette.py scripts/viz/timeline.py scripts/viz/story_kit.py scripts/viz/engine_kit.py scripts/viz/company_kit.py scripts/viz/mini_kit.py,$(wildcard scripts/viz/*.py))

.PHONY: setup check data pages links nav-check audit audit-check reference reference-check interactive-check offline mermaid tests visuals-check visuals interactive calc nav labs zh-status check-external

setup:            ## install what the checks need
	$(PY) -m pip install -r requirements.txt
	npm install --no-audit --no-fund

check: data pages links nav-check audit-check reference-check interactive-check tests visuals-check offline mermaid   ## everything that must pass before a push
	@echo "All checks passed."

data:             ## CSV files against data/schema.yml
	@$(PY) scripts/checks/check_data.py
pages:            ## templates, captions, word counts, quotes, viewed pictures
	@$(PY) scripts/checks/check_pages.py
links:            ## internal links, pinned source links
	@$(PY) scripts/checks/check_links.py
audit:            ## rebuild the audit tables from data/audit_*.csv
	@$(PY) scripts/build_audit.py
audit-check:
	@$(PY) scripts/build_audit.py --check
reference:        ## rebuild the reference lists and page 6.4 from data/
	@$(PY) scripts/build_reference.py
reference-check:
	@$(PY) scripts/build_reference.py --check
nav-check:
	@$(PY) scripts/build_nav.py --check
interactive-check:
	@$(PY) scripts/build_interactive.py --check
tests:            ## labs, simulators, calculations
	@$(PY) -m unittest discover -s tests 2>&1 | tail -4
visuals-check:    ## every picture can be rebuilt and matches its script
	@$(PY) scripts/checks/check_visuals.py
offline:          ## interactive pages with the network off
	@node scripts/checks/check_offline.mjs
mermaid:          ## diagrams render with the real library
	@node scripts/checks/check_mermaid.mjs

visuals: calc     ## redraw every picture
	@for f in $(VIZ); do $(PY) $$f || exit 1; done
	@$(PY) scripts/register_visuals.py
interactive:      ## rebuild the offline pages from scripts/interactive and data/
	@$(PY) scripts/build_interactive.py
calc:             ## rebuild offline calculations
	@$(PY) scripts/calc/deepseek_day.py > /dev/null
	@$(PY) scripts/calc/speculation_cost.py > /dev/null
	@$(PY) scripts/calc/token_cost.py > /dev/null
	@$(PY) scripts/calc/one_dollar.py > /dev/null
nav:              ## rebuild contents tables
	@$(PY) scripts/build_nav.py
labs:
	@for f in labs/*/lab.py; do echo "== $$f"; $(PY) $$f || exit 1; done
zh-status:        ## which Chinese reference pages are older than their English page
	@$(PY) scripts/checks/zh_status.py
check-external:   ## open every outside link (slow, needs the network)
	@$(PY) scripts/checks/check_links.py --external
