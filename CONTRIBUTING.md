# Contributing to open-quant-utils

Thanks for contributing! Every pull request should add a real, tested quantitative function.

## Rules for Pull Requests
1. **Check open issues first** and comment on one to claim it (or open a new issue proposing your function).
2. **Pure Python only** — use the Python standard library (no `numpy`, `pandas`, or external packages).
3. **Include type hints and input validation** — raise `ValueError` for invalid inputs (e.g., empty lists, negative periods, division by zero).
4. **Export your function** in `src/open_quant_utils/__init__.py`.
5. **Add unit tests** in `tests/` covering standard cases and at least one invalid-input edge case.

## Running Tests Locally
```bash
pip install pytest
PYTHONPATH=src pytest -q
```
