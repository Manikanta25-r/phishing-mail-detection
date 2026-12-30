import csv
from pathlib import Path


def _safe_csv_value(value):
    """Make text beginning with spreadsheet formula characters inert in CSV files."""
    text = str(value if value is not None else "")
    if text.startswith(("=", "+", "-", "@", "\t", "\r")):
        return "'" + text
    return text


def create_csv_report(results, output_path):
    """Save analysis results as a CSV report."""
    columns = [
        "file", "sender", "recipient", "subject",
        "date", "status", "score", "reasons"
    ]
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open("w", newline="", encoding="utf-8-sig") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=columns)
        writer.writeheader()
        for item in results:
            row = {key: _safe_csv_value(item.get(key, "")) for key in columns}
            row["reasons"] = _safe_csv_value(" | ".join(item.get("reasons", [])))
            writer.writerow(row)
