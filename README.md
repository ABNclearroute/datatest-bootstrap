# datatest-bootstrap

CLI (`dtp`) to bootstrap a standardized pytest testing framework for data product repos.

## Install

```bash
# From source (after clone)
pip install -e .

# Or from GitHub
pip install git+https://github.com/ABNclearroute/datatest-bootstrap.git
```

## Quick start

```bash
cd your-data-repo
dtp bootstrap data-tests
pip install -r requirements.txt
pytest
```

## Commands

| Command | Description |
|---------|-------------|
| `dtp bootstrap data-tests` | Create testing structure (tests/, clients/, pytest.ini, CI, etc.) |
| `dtp validate` | Check that required files and folders exist |
| `dtp upgrade` | Update templates (keeps your customizations) |
| `dtp upgrade --force` | Overwrite all files with latest templates |

## What gets created

- **tests/** — `unit/`, `integration/`, `bdd/` (with example test)
- **clients/** — `snowflake_client.py`, `airflow_client.py`
- **Config** — `pytest.ini`, `conftest.py`, `requirements.txt`
- **Copilot** — `.copilot-instructions.md` (AI prompt guidance)
- **CI** — `.github/workflows/tests.yml`

## Upgrades

After `pip install -U datatest-platform`:

- **`dtp upgrade`** — Updates config files (pytest.ini, requirements.txt, CI). Keeps customized files.
- **`dtp upgrade --force`** — Overwrites everything with latest templates.

## Requirements

- Python 3.9+
- Typer (installed automatically)
