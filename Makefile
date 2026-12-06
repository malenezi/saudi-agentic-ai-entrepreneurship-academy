.PHONY: check links opportunities evidence twins figures diagnostic hub pages test

# Everything CI runs. Python 3.9 or newer, standard library only; Node 18 or newer for the static pages.
check: links opportunities evidence twins figures diagnostic hub pages test

links:
	python3 tools/check_repo.py

opportunities:
	python3 tools/check_opportunities.py

evidence:
	python3 tools/check_evidence_records.py

twins:
	python3 tools/check_twins.py

figures:
	python3 tools/check_figures.py

diagnostic:
	python3 tools/build_diagnostic.py --check

hub:
	python3 tools/build_hub.py --check

pages:
	python3 tools/build_pages.py --check

test:
	python3 -m unittest discover -s tests
