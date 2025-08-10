SHELL := /bin/bash

.PHONY: all install lint format test run clean

all: lint test

install:
	uv sync
	pre-commit install

lint:
	source .venv/bin/activate && ruff check .
	source .venv/bin/activate && mypy src/

format:
	source .venv/bin/activate && ruff format .

test:
	source .venv/bin/activate && PYTHONPATH=. pytest --cov=src --cov-report=term-missing --no-cov-on-fail tests/

run:
	source .venv/bin/activate && python -c "from src.my_module.main import add; print(f'Result of add(1, 2): {add(1, 2)}')"

clean:
	find . -type f -name "*.pyc" -delete
	find . -type d -name "__pycache__" -delete
	rm -rf .pytest_cache .mypy_cache .ruff_cache .coverage .DS_Store
