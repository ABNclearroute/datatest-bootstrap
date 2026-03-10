"""Snowflake test utilities for data product testing."""

from typing import Any


def get_test_connection_config() -> dict[str, Any]:
    """Return a config dict for Snowflake test connections."""
    return {
        "account": "test_account",
        "user": "test_user",
        "warehouse": "test_warehouse",
        "database": "test_db",
        "schema": "test_schema",
    }


def execute_test_query(conn_config: dict[str, Any], query: str) -> list[dict]:
    """Execute a query (mock for testing)."""
    return []
