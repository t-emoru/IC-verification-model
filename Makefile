# Convenience targets. Each wraps a numbered script in scripts/ so that stage
# order stays visible from the command line.

.PHONY: install lint test audit manifests validate-data smoke

install:
	pip install -e ".[dev]"

lint:
	ruff check src tests scripts
	mypy src

test:
	pytest -q

# --- Stage 0 (blocking) ----------------------------------------------------
audit:
	python scripts/00_audit_raw.py

manifests:
	python scripts/01_build_manifests.py

validate-data:
	python scripts/02_validate_data.py

smoke:
	pytest -q -m "not slow and not gpu and not requires_data"
