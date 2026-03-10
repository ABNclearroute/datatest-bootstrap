"""Shared configuration for bootstrap and upgrade."""

from pathlib import Path

_TEMPLATES = Path(__file__).resolve().parent / "templates"

# overwritable = safe to overwrite on upgrade (structural config)
# preserved = skip on upgrade unless --force (often customized)
MAPPINGS = [
    # Repo config
    ("repo/pytest.ini", "pytest.ini", "overwritable"),
    ("repo/requirements.txt", "requirements.txt", "overwritable"),
    ("repo/conftest.py", "conftest.py", "preserved"),
    # Test directories
    ("tests/unit", "tests/unit", "preserved"),
    ("tests/integration", "tests/integration", "preserved"),
    ("tests/bdd", "tests/bdd", "preserved"),
    # Clients
    ("clients/snowflake_client.py", "clients/snowflake_client.py", "preserved"),
    ("clients/airflow_client.py", "clients/airflow_client.py", "preserved"),
    # Copilot
    ("copilot/copilot-instructions.md", ".copilot-instructions.md", "preserved"),
    # CI
    ("ci/github-actions.yml", ".github/workflows/tests.yml", "overwritable"),
]


def get_template_path(rel: str) -> Path:
    return _TEMPLATES / rel


def get_dtp_version() -> str:
    """Current template/package version."""
    try:
        import importlib.metadata
        return importlib.metadata.version("datatest-platform")
    except Exception:
        return "0.1.0"
