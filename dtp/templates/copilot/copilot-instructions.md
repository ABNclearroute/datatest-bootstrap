# Copilot Instructions for Data Product Tests

When generating tests in this repository:

- Use **pytest**
- Follow structure under `tests/`
  - `tests/unit/` for unit tests
  - `tests/integration/` for integration tests
  - `tests/bdd/` for BDD-style tests

- Include test scenarios such as:
  - `happy_path`
  - `invalid_input`
  - `exception_case`

- Use Snowflake test utilities from `clients/snowflake_client.py`
- Use Airflow mocks from `clients/airflow_client.py`
