from data_cleaning import clean_data
from csv_export import export_to_csv
sample_records = [
    {
        "name": "Ethiopia",
        "region": "Africa",
        "population": "130000000",
        "capital": "Addis Ababa",
        "currency": "Birr",
        "languages": "Amharic"
    },
    {
        "name": "France",
        "region": None,
        "population": "68000000",
        "capital": None,
        "currency": "Euro",
        "languages": "French"
    },
    {
        "name": "",
        "region": "Europe",
        "population": "1000000",
        "capital": "Unknown",
        "currency": "Euro",
        "languages": "English"
    },
    {
        "name": "Invalid Country",
        "region": "Asia",
        "population": "unknown",
        "capital": "Unknown",
        "currency": "Unknown",
        "languages": "Unknown"
    }
]
cleaned = clean_data(sample_records)

print(cleaned)
print("Number of valid records:", len(cleaned))
export_to_csv(cleaned)