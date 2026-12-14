import csv
import os


def export_to_csv(records, filename="countries_cleaned.csv"):
    """Export cleaned country records to a CSV file."""

    if not records:
        print("No cleaned country records to export.")
        return

    fieldnames = [
        "name",
        "region",
        "population",
        "capital",
        "currency",
        "languages"
    ]

    try:
        with open(filename, mode="w", newline="", encoding="utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(records)

        print(f"Successfully exported {len(records)} countries.")
        print("CSV file saved to:", os.path.abspath(filename))

    except OSError as error:
        print(f"Could not export CSV file: {error}")