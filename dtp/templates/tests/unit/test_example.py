"""Example unit test - demonstrates happy_path and invalid_input scenarios."""

import pytest


def test_happy_path(sample_fixture):
    """Example: happy path scenario."""
    assert sample_fixture["status"] == "ok"


def test_invalid_input():
    """Example: invalid input scenario."""
    with pytest.raises(ValueError):
        raise ValueError("invalid input")
