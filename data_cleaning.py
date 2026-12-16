
def clean_data(records):
    """Clean country records and return valid records."""

    cleaned_records = []

    for country in records:
        name = country.get("name")

        
        if not name or not str(name).strip():
            continue

        
        population = country.get("population")

        try:
            population = int(population)
        except (ValueError, TypeError):
            continue

        
        if population < 0:
            continue

        
        cleaned_country = {
            "name": str(name).strip(),
            "region": str(country.get("region") or "Unknown").strip(),
            "population": population,
            "capital": str(country.get("capital") or "Unknown").strip(),
            "currency": str(country.get("currency") or "Unknown").strip(),
            "languages": str(country.get("languages") or "Unknown").strip()
        }

        cleaned_records.append(cleaned_country)

    return cleaned_records
