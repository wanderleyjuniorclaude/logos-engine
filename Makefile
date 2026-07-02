.PHONY: install run lint format typecheck test check pre-commit clean

install:
	uv sync --all-groups

run:
	uv run uvicorn logos_api.main:app --app-dir apps/api/src --reload

lint:
	uv run ruff check .

format:
	uv run ruff format .
	uv run black .

typecheck:
	uv run mypy .

test:
	uv run pytest

check: lint format typecheck test

pre-commit:
	uv run pre-commit run --all-files

clean:
	python -c "import shutil, pathlib; [shutil.rmtree(p, ignore_errors=True) for p in pathlib.Path('.').rglob('__pycache__')]"
	python -c "import shutil; [shutil.rmtree(p, ignore_errors=True) for p in ['.pytest_cache', '.mypy_cache', '.ruff_cache', 'htmlcov']]"
