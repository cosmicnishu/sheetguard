# SheetGuard

A lightweight open-source command-line tool for checking CSV and Excel files before analysis.

SheetGuard helps analysts, students, and small teams catch common spreadsheet problems:
- Missing values and blank strings
- Duplicate rows
- Completely empty rows or columns
- Mixed value types within a column

It runs locally. Your files are not uploaded anywhere, and the tool never modifies your data.

## Quick start

```bash
pip install -e .
sheetguard sample.csv
```

For Excel files:

```bash
pip install -e ".[excel]"
sheetguard workbook.xlsx --sheet Sales
```

Save a machine-readable report:

```bash
sheetguard sample.csv --json report.json
```

## Development

```bash
python -m pip install -e ".[dev]"
pytest
```

## Roadmap
- [ ] Configurable validation rules
- [ ] HTML report output
- [ ] Column-level rules for emails, dates and numeric ranges
- [ ] More spreadsheet formats
- [ ] Pre-commit integration

## Contributing

Issues and pull requests are welcome. Please use small synthetic examples when reporting bugs. Never upload confidential or personal data.

## License

MIT
