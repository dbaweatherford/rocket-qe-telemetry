# rocket-qe-telemetry

Minimal pytest practice project for interview prep.

## Quickstart (Windows PowerShell)
```powershell
python -m venv .venv
. .venv\Scripts\Activate.ps1
python -m pip install -U pip
pip install pytest pytest-cov
pytest -m smoke
pytest --cov=src --cov-report=term-missing --cov-fail-under=80
```

## Structure
- `src/rocket_qe/*` small modules to test
- `tests/*` pytest tests with fixtures, parametrize, monkeypatch, skip, xfail
- `.github/workflows/ci.yml` GitHub Actions CI example
