"""Validate that the testing framework is properly configured."""

from pathlib import Path


def _check(name: str, path: Path, expected: bool = True) -> bool:
    """Check if path exists. Print status and return True if valid."""
    exists = path.exists()
    symbol = "✓" if exists == expected else "✗"
    status = "exists" if path.is_dir() else "found"
    print(f"{symbol} {name} {status}")
    return exists


def run() -> None:
    """Validate required folders and files in the current directory."""
    cwd = Path.cwd()

    checks = [
        ("tests/unit", cwd / "tests" / "unit"),
        ("tests/integration", cwd / "tests" / "integration"),
        ("tests/bdd", cwd / "tests" / "bdd"),
        ("pytest.ini", cwd / "pytest.ini"),
        ("conftest.py", cwd / "conftest.py"),
        ("CI workflow", cwd / ".github" / "workflows" / "tests.yml"),
        (".dtp-version", cwd / ".dtp-version"),
    ]

    for name, path in checks:
        _check(name, path)
