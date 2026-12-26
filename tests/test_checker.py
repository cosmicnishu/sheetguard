import pandas as pd
from sheetguard.checker import inspect_dataframe


def test_detects_missing_and_duplicate_rows():
    df = pd.DataFrame({"name": ["Asha", "Asha", None], "city": ["Delhi", "Delhi", "Pune"]})
    report = inspect_dataframe(df)
    codes = {issue["code"] for issue in report["issues"]}
    assert "missing_values" in codes
    assert "duplicate_rows" in codes


def test_clean_data_has_no_issues():
    df = pd.DataFrame({"id": [1, 2, 3], "city": ["Delhi", "Pune", "Jaipur"]})
    assert inspect_dataframe(df)["issues_count"] == 0
