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

        country["name"] = str(name).strip()

        country["population"] = population
        country["region"] = str(country.get("region") or "Unknown").strip()
        country["capital"] = str(country.get("capital") or "Unknown").strip()
        country["currency"] = str(country.get("currency") or "Unknown").strip()
        country["languages"] = str(country.get("languages") or "Unknown").strip()

        cleaned_records.append(country)

    return cleaned_records