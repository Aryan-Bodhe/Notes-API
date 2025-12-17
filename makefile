# -------- Config --------
PYTHON := python3
PYTEST := pytest

# -------- Targets --------

.PHONY: help test clean clean-pyc clean-pytest clean-all

help:
	@echo "Available commands:"
	@echo "  make test        Run pytest"
	@echo "  make clean       Remove all temp/cache files"
	@echo "  make clean-pyc   Remove Python bytecode"
	@echo "  make clean-pytest Remove pytest artifacts"

# Run tests
test:
	$(PYTEST) -v

# Remove Python cache files
clean-pyc:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.py[cod]" -delete
	find . -type f -name "*~" -delete

# Remove pytest artifacts
clean-pytest:
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov

# Full cleanup
clean: clean-pyc clean-pytest
	@echo "Cleanup complete."
