# Convenience targets. Each wraps a numbered script in scripts/ so that stage
# order stays visible from the command line.

.PHONY: install install-data lint test audit manifests validate-data smoke inventory preview

install:
	pip install -e ".[dev]"

# Stage-0 tooling only: no GPU, no training stack.
install-data:
	pip install -r requirements-data.txt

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

# --- Stage 0 reconnaissance (run these first) ----------------------------
# Reports what is actually on disk. Read-only, header-only, safe on terabytes.
inventory:
	python scripts/03_inventory_raw.py

# Renders sample figures for every dataset it can find, into previews/.
preview:
	python scripts/04_preview_samples.py --all
