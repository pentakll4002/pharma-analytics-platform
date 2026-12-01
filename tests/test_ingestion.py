import os
import glob
import pytest
import pandas as pd


DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")


def test_data_directory_exists():
    """Verify that the raw data directory exists."""
    assert os.path.isdir(DATA_DIR), f"Missing data directory: {DATA_DIR}"


def test_csv_files_present_and_non_empty():
    """Verify that CSV files exist in data/ and are non-empty."""
    csv_files = glob.glob(os.path.join(DATA_DIR, "*.csv"))
    assert len(csv_files) > 0, "No CSV files found in data/ directory"
    for file_path in csv_files:
        assert os.path.getsize(file_path) > 0, f"Empty CSV file: {file_path}"


def test_sample_csv_schema_readable():
    """Verify the first CSV file can be parsed by pandas with at least one row."""
    csv_files = sorted(glob.glob(os.path.join(DATA_DIR, "*.csv")))
    if not csv_files:
        pytest.skip("No CSV files available to validate")
    df = pd.read_csv(csv_files[0], nrows=10)
    assert not df.empty, "CSV file has no data rows"
    assert len(df.columns) > 1, "CSV file should have multiple columns"
