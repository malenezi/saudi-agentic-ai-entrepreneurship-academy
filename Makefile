.PHONY: check links opportunities twins diagnostic hub pages test

# Everything CI runs. Python 3.9 or newer, standard library only; Node 18 or newer for the static pages.
check: links opportunities twins diagnostic hub pages test

links:
	python3 tools/check_repo.py

opportunities:
	python3 tools/check_opportunities.py

twins:
	python3 tools/check_twins.py

diagnostic:
	python3 tools/build_diagnostic.py --check

hub:
	python3 tools/build_hub.py --check

pages:
	python3 tools/build_pages.py --check

test:
	python3 -m unittest discover -s tests
