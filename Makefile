.PHONY: check links opportunities test

# Everything CI runs. Python 3.9 or newer, standard library only.
check: links opportunities test

links:
	python3 tools/check_repo.py

opportunities:
	python3 tools/check_opportunities.py

test:
	python3 -m unittest discover -s tests
