import csv


def create_csv_report(results, output_path):
    """Save the current analysis results as a CSV report."""
    columns = ["file", "sender", "recipient", "subject", "date", "status", "score", "reasons"]
    with open(output_path, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=columns)
        writer.writeheader()
        for item in results:
            row = {key: item.get(key, "") for key in columns}
            row["reasons"] = " | ".join(item.get("reasons", []))
            writer.writerow(row)
