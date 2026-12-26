from pathlib import Path
from typing import Any
import pandas as pd


def load_table(path: str | Path, sheet: str | None = None) -> pd.DataFrame:
    path = Path(path)
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(path)
    if suffix in {".xlsx", ".xls"}:
        return pd.read_excel(path, sheet_name=sheet or 0)
    raise ValueError("Supported formats are .csv, .xlsx and .xls")


def inspect_dataframe(df: pd.DataFrame) -> dict[str, Any]:
    """Return a JSON-serializable summary of common data-quality issues."""
    rows, cols = df.shape
    issues: list[dict[str, Any]] = []

    for name in df.columns[df.columns.duplicated()].tolist():
        issues.append({"severity": "warning", "code": "duplicate_column_name",
                       "column": str(name), "message": f"Duplicate column name: {name}"})

    if rows and cols:
        empty_rows = int(df.isna().all(axis=1).sum())
        if empty_rows:
            issues.append({"severity": "warning", "code": "empty_rows", "count": empty_rows,
                           "message": f"{empty_rows} fully empty rows"})

        for column in df.columns:
            series = df[column]
            missing = int(series.isna().sum())
            if missing:
                issues.append({"severity": "warning", "code": "missing_values",
                               "column": str(column), "count": missing,
                               "percentage": round(missing / rows * 100, 2),
                               "message": f"{missing} missing values ({missing / rows * 100:.2f}%)"})

            non_null = series.dropna()
            if len(non_null) > 1 and non_null.map(lambda x: type(x).__name__).nunique() > 1:
                issues.append({"severity": "warning", "code": "mixed_types",
                               "column": str(column),
                               "message": f"Column '{column}' contains mixed value types"})

            if series.dtype == "object":
                blanks = int((series.dropna().astype(str).str.strip() == "").sum())
                if blanks:
                    issues.append({"severity": "warning", "code": "blank_strings",
                                   "column": str(column), "count": blanks,
                                   "message": f"Column '{column}' contains {blanks} blank strings"})

            if series.isna().all():
                issues.append({"severity": "warning", "code": "empty_column",
                               "column": str(column),
                               "message": f"Column '{column}' is completely empty"})

        duplicate_rows = int(df.duplicated().sum())
        if duplicate_rows:
            issues.append({"severity": "warning", "code": "duplicate_rows",
                           "count": duplicate_rows,
                           "message": f"{duplicate_rows} fully duplicated rows"})

    return {"file_rows": int(rows), "file_columns": int(cols),
            "issues_count": len(issues), "issues": issues}
