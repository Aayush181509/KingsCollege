# Makefile for the King's College AI Center planning repo and training site.
# Run `make` or `make help` to list the commands.
# Publishing is done by GitHub Actions (.github/workflows/docs.yml) on every push to main,
# so there is no deploy target: commit and push instead.

SHELL  := /bin/bash
VENV   := .venv
PY     := $(VENV)/bin/python
MKDOCS := NO_MKDOCS_2_WARNING=1 $(VENV)/bin/mkdocs
CHROME := /Applications/Google Chrome.app/Contents/MacOS/Google Chrome
PDF    := "$(CHROME)" --headless=new --disable-gpu --virtual-time-budget=5000 --no-pdf-header-footer

.DEFAULT_GOAL := help
.PHONY: help install serve build dashboard handout planning-pdf all clean

help: ## List the commands
	@grep -E '^[a-z-]+:.*## ' $(MAKEFILE_LIST) | awk -F ':.*## ' '{printf "  make %-13s %s\n", $$1, $$2}'

install: ## Create .venv and install MkDocs (run once)
	python3 -m venv $(VENV)
	$(PY) -m pip install -q -r requirements-docs.txt

serve: ## Preview the training site at http://127.0.0.1:8000
	$(MKDOCS) serve

build: ## Build the training site into site/ (strict, as on GitHub)
	$(MKDOCS) build --strict

dashboard: ## Rebuild the planning dashboard from the Markdown modules
	python3 tools/build_dashboard.py

handout: ## Export the session handout to PDF
	$(PDF) --print-to-pdf=docs/session-01-handout.pdf "file://$(CURDIR)/docs/session-01-handout.html"

planning-pdf: ## Export the administration deck to PDF
	$(PDF) --print-to-pdf=docs/planning/AI-resources-Kings-College.pdf "file://$(CURDIR)/docs/planning/index.html"

all: dashboard handout planning-pdf build ## Rebuild everything, then build the site

clean: ## Remove the built site
	rm -rf site
