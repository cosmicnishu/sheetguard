import argparse
import json
import sys
from pathlib import Path
from .checker import inspect_dataframe, load_table


def main() -> None:
    parser = argparse.ArgumentParser(description="Find common data-quality issues in CSV and Excel files.")
    parser.add_argument("file", help="Path to a .csv, .xlsx or .xls file")
    parser.add_argument("--sheet", help="Excel sheet name (defaults to first sheet)")
    parser.add_argument("--json", dest="json_path", help="Write report to this JSON file")
    args = parser.parse_args()

    try:
        report = inspect_dataframe(load_table(args.file, args.sheet))
    except Exception as exc:
        print(f"Error: {exc}", file=sys.stderr)
        raise SystemExit(2)

    print(f"\nSheetGuard report: {Path(args.file).name}")
    print(f"Rows: {report['file_rows']:,} | Columns: {report['file_columns']:,}")
    print(f"Issues found: {report['issues_count']}")
    if report["issues"]:
        print("\nWarnings")
        for issue in report["issues"]:
            print(f"- {issue['message']}")
    else:
        print("\nNo common data-quality issues detected.")
    print("\nNo data was modified.")

    if args.json_path:
        Path(args.json_path).write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(f"JSON report written to {args.json_path}")


if __name__ == "__main__":
    main()
