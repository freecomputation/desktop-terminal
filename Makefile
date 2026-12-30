.PHONY: check check-ui

PYTHON ?= python3

check:
	PYTHONPATH=terminal_core $(PYTHON) -B -m unittest discover -v
	$(PYTHON) -I desktop-terminal --help >/dev/null

check-ui:
	$(PYTHON) -I check_surface.py
