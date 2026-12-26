.PHONY: check links opportunities evidence twins figures diagnostic hub venture founder pathways pages chrome test rtl companions

# Everything CI runs. Python 3.9 or newer, standard library only; Node 18 or newer for the static pages.
check: links opportunities evidence twins figures diagnostic hub venture founder pathways pages chrome test rtl companions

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

venture:
	python3 tools/build_venture.py --check

# Start here, Quick wins and Cases by problem: every reference resolves to a catalog resource or a page heading.
founder:
	python3 tools/build_founder.py --check

# The three pathways, the first 60 minutes and the page for institutions: every card is a catalog resource or a page on disk.
pathways:
	python3 tools/build_pathways.py --check

pages:
	python3 tools/build_pages.py --check

# The hand-written pages (tools, reader, workbook) carry the same header, footer and style links as the generated ones.
chrome:
	python3 tools/build_chrome.py --check

test:
	python3 -m unittest discover -s tests

# Arabic direction, checked with Bayan's bidi_lint (github.com/malenezi/bayan): the landing pages, diagnostic,
# resource hub, catalogue, workbook and every static page, then the decks with its deck profile. Bayan is not
# copied here; CI checks it out beside this repository. Locally: clone Bayan next to this folder, or pass BAYAN=path.
BAYAN ?= ../bayan
RTL_PAGES = index.html index.en.html pathways.html pathways.en.html first-hour.html first-hour.en.html institutions.html institutions.en.html start.html start.en.html quick-wins.html quick-wins.en.html cases.html cases.en.html diagnostic.html diagnostic.en.html hub.html hub.en.html explore.html explore.en.html \
	tools.html tools.en.html library.html read.html workbook pages venture

rtl:
	@if [ -f "$(BAYAN)/shared/scripts/bidi_lint.py" ]; then \
	  python3 $(BAYAN)/shared/scripts/bidi_lint.py --strict $(RTL_PAGES) && \
	  python3 $(BAYAN)/shared/scripts/bidi_lint.py --strict --profile deck 03-courses/*/slides/*.html; \
	else echo "rtl: skipped, Bayan not found at $(BAYAN) (git clone https://github.com/malenezi/bayan $(BAYAN), or make rtl BAYAN=path)"; fi

# Every link into Riyada or Bayan points to a file that exists there (the Academy links, never copies).
RIYADA ?= ../riyada

companions:
	python3 tools/check_companion_links.py --riyada $(RIYADA) --bayan $(BAYAN)
