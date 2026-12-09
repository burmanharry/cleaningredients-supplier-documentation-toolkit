"""Count documented fields, not product quality. No network or external libraries."""
import csv
import sys

REQUIRED = ("ingredient_grade", "lot_id", "dates", "lab_signoff",
            "identity_assay", "methods_units", "criteria_results", "followup")

def summarize(row):
    statuses = [row.get(key, "").strip().lower() for key in REQUIRED]
    documented = sum(value == "documented" for value in statuses)
    unresolved = [key for key, value in zip(REQUIRED, statuses) if value != "documented"]
    return documented, unresolved

def main(path):
    with open(path, encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        missing = set(("supplier", *REQUIRED)) - set(reader.fieldnames or ())
        if missing:
            raise ValueError("Missing CSV columns: " + ", ".join(sorted(missing)))
        for row in reader:
            count, unresolved = summarize(row)
            print(f"{row['supplier']}: {count}/{len(REQUIRED)} documented")
            print("  Follow up: " + (", ".join(unresolved) or "none marked unresolved"))

if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python coverage.py comparison.csv")
    main(sys.argv[1])
