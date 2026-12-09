import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_URL = "https://api.restcountries.com/countries/v5?limit=5"  # Replace with your chosen API endpoint

def fetch_data():
    """Fetch data from the API. Returns the raw JSON response, or an empty list on failure."""
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
    if not api_key:
        print("API key not found.")
        return []
    try:
        response = requests.get(
            API_URL,
            headers={"Authorization": f"Bearer {api_key}"}
)
        response.raise_for_status()
        data = response.json()
        
       
        return data
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []
    
def process_data(data):
    """Extract and transform the fields you need."""
    results = []

    for country in data["data"]["objects"]:
        country_info = {
            "name": country["names"]["common"],
            "region": country["region"],
            "population": country["population"],
            "capital": ", ".join(
                item.get("name", "Unknown")
                for item in (country.get("capitals") or [])
),
            "currency": ", ".join(
                item.get("name", "Unknown")
                for item in (country.get("currencies") or [])
),
            "languages": ", ".join(
                item.get("name", "Unknown")
                for item in (country.get("languages") or [])
)

        }

        results.append(country_info)

    return results

def filter_by_region(results):
    available_regions = sorted({
        country["region"] for country in results
    })

    print("Available regions:", ", ".join(available_regions))

    region = input("Enter a region: ").strip()

    matches = []

    for country in results:
        if country["region"].lower() == region.lower():
            matches.append(country)

    if not matches:
        print("No countries found for that region.")

    return matches

def search_by_country(results):
    search_name = input("Enter a country name: ").strip()

    matches = []

    for country in results:
        if search_name.lower() in country["name"].lower():
            matches.append(country)

    if not matches:
        print("Country not found.")

    return matches

def display_results(results):
    """Print results to the terminal in a readable format."""
    for country in results:
        print("--------------------")
        print("Country:", country["name"])
        print("Region:", country["region"])
        print(f"Population: {country['population']:,}")
        print("Capital:", country["capital"])
        print("Currency:", country["currency"])
        print("Languages:", country["languages"])


def main():
    data = fetch_data()
    if not data:
        return

    records = process_data(data)

    while True:
        print("\n1. Search by region")
        print("2. Search by country")
        print("3. Exit")

        choice = input("Choose an option (1, 2, or 3): ")

        if choice == "1":
            filtered_records = filter_by_region(records)
            display_results(filtered_records)

        elif choice == "2":
            filtered_records = search_by_country(records)
            display_results(filtered_records)

        elif choice == "3":
            print("Thank you for using Country Explorer!")
            break

        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
