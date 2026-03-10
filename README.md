# datatest-platform

CLI tool to quickly bootstrap a standardized testing framework for data product repositories.

## Install

```bash
pip install -e .
```

## Usage

**Bootstrap** a data product testing framework:

```bash
dtp bootstrap data-tests
```

This creates:
- `tests/unit/`, `tests/integration/`, `tests/bdd/` (with an example test)
- `clients/snowflake_client.py`, `clients/airflow_client.py`
- `pytest.ini`, `conftest.py`, `requirements.txt`
- `.copilot-instructions.md` (GitHub Copilot guidance)
- `.github/workflows/tests.yml` (CI pipeline)

**Upgrade** (after `pip install -U datatest-platform`):

```bash
dtp upgrade           # Add new files, update config; keep customized files
dtp upgrade --force   # Overwrite all files with latest templates
```

**Validate** the setup:

```bash
dtp validate
```

Example output:
```
✓ tests/unit exists
✓ tests/integration exists
✓ tests/bdd exists
✓ pytest.ini found
✓ conftest.py found
✓ CI workflow exists
✓ .dtp-version found
```

### File categories (for upgrades)

| Category | Files | Upgrade behavior |
|----------|-------|------------------|
| **Overwritable** | pytest.ini, requirements.txt, .github/workflows/tests.yml | Always updated |
| **Preserved** | conftest.py, clients/*, .copilot-instructions.md, tests/ | Skipped unless `--force` |

## Requirements

- Python 3.9+
- Typer
