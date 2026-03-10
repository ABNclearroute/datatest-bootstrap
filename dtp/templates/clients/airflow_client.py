"""Airflow mocks for data product testing."""

from unittest.mock import MagicMock


def get_mock_dag() -> MagicMock:
    """Return a mock Airflow DAG for testing."""
    dag = MagicMock()
    dag.dag_id = "test_dag"
    dag.tasks = []
    return dag


def get_mock_task(task_id: str = "test_task") -> MagicMock:
    """Return a mock Airflow task for testing."""
    task = MagicMock()
    task.task_id = task_id
    return task
