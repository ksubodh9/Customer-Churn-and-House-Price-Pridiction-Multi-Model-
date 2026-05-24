# Tests directory

This directory contains all test files for the project.

## Running Tests

```bash
# Run all tests
pytest

# Run with coverage report
pytest --cov=. --cov-report=html

# Run specific test file
pytest tests/test_main.py

# Run with verbose output
pytest -v
```

## Test Structure

- `test_main.py` - Tests for main FastAPI application
- `test_*.py` - Add more test files as needed

## Writing Tests

Use pytest conventions:
- Test files: `test_*.py`
- Test classes: `Test*`
- Test functions: `test_*`

See [pytest documentation](https://docs.pytest.org) for more info.
