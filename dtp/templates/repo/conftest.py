"""Pytest configuration and shared fixtures for data product tests."""

import pytest


@pytest.fixture
def sample_fixture():
    """Example fixture for tests."""
    return {"status": "ok"}
