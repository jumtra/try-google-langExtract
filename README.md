# Python Template Project

A basic Python template project demonstrating a simple module with arithmetic operations, set up with `hatch` for dependency management, `pytest` for testing, `mypy` for type checking, and `ruff` for linting.

## Installation

1. **Clone the repository:**

    ```bash
    git clone https://github.com/jumtra/python-template.git
    cd python-template
    ```

2. **Create and activate a virtual environment:**

    ```bash
    uv venv
    source .venv/bin/activate
    ```

3. **Install dependencies:**

    ```bash
    uv add --group dev
    uv add
    ```

## Usage

You can import and use the `add` and `subtract` functions from `my_module`:

```python
from my_module.main import add, subtract

result_add = add(5, 3)
print(f"5 + 3 = {result_add}") # Output: 5 + 3 = 8

result_subtract = subtract(10, 4)
print(f"10 - 4 = {result_subtract}") # Output: 10 - 4 = 6
```

## Testing

To run the tests, use `pytest`:

```bash
uv run pytest
```

This will also generate a coverage report.

## Linting and Type Checking

To ensure code quality and consistency, you can run `ruff` for linting and `mypy` for type checking:

```bash
uv run ruff check .
uv run mypy src/
```
