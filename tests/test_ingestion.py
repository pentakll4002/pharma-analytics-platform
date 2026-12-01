import os
import glob
import pytest
import pandas as pd


ROOT_DIR = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(ROOT_DIR, "data")


def test_project_structure_exists():
    """Verify core project files exist in the repository."""
    assert os.path.isfile(os.path.join(ROOT_DIR, "app.py")), "Missing app.py"
    assert os.path.isfile(os.path.join(ROOT_DIR, "dbt_project.yml")), "Missing dbt_project.yml"
    assert os.path.isfile(os.path.join(ROOT_DIR, "models", "marts", "fct_sales.sql")), "Missing fct_sales.sql"
    assert os.path.isfile(os.path.join(ROOT_DIR, "snapshots", "snap_products.sql")), "Missing snap_products.sql"


def test_csv_files_present_and_non_empty():
    """Verify that CSV files in data/ are non-empty when data/ is present locally."""
    if not os.path.isdir(DATA_DIR):
        pytest.skip("data/ directory is gitignored and not present in CI")
    csv_files = glob.glob(os.path.join(DATA_DIR, "*.csv"))
    assert len(csv_files) > 0, "No CSV files found in data/ directory"
    for file_path in csv_files:
        assert os.path.getsize(file_path) > 0, f"Empty CSV file: {file_path}"


def test_sample_csv_schema_readable():
    """Verify the first CSV file can be parsed by pandas with at least one row."""
    if not os.path.isdir(DATA_DIR):
        pytest.skip("data/ directory is gitignored and not present in CI")
    csv_files = sorted(glob.glob(os.path.join(DATA_DIR, "*.csv")))
    if not csv_files:
        pytest.skip("No CSV files available to validate")
    df = pd.read_csv(csv_files[0], nrows=10)
    assert not df.empty, "CSV file has no data rows"
    assert len(df.columns) > 1, "CSV file should have multiple columns"
