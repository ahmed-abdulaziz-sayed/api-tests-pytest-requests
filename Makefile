.PHONY: install test smoke lint format

install:
	pip install -r requirements.txt -r requirements-dev.txt

test:
	pytest

smoke:
	pytest -m smoke

lint:
	ruff check .
	ruff format --check .

format:
	ruff check --fix .
	ruff format .
