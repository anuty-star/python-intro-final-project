# Country Explorer CLI

Country Explorer is a Python command-line application that retrieves country information from the REST Countries API. Users can search for countries by region or country name and view details such as population, capital, currency, and languages.

## API

This project uses the [REST Countries API](https://restcountries.com/).

The program retrieves country data using the API endpoint:

`https://api.restcountries.com/countries/v5?limit=5`

An API key is required and is read from an environment variable named `RESTCOUNTRIES_API_KEY`.

## Installation


python test_cleaning.py

1. Clone the repository:

   ```bash
   git clone https://github.com/Code-the-Dream-School/python-intro-final-project.git
   cd python-intro-final-project
   ```

2. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

3. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## API Key Setup


1. Create a `.env` file in the project folder.
2. Add your API key:

   RESTCOUNTRIES_API_KEY=your_api_key_here

3. Keep the `.env` file private. It is excluded from Git using `.gitignore`.


## Usage

Run the program:

```bash
python main.py
```

The program displays a menu with four options:

1. Search by region
2. Search by country
3. Export cleaned data to CSV
4. Exit

## CLI Interactions

- **Search by region:** Enter a region name, such as Africa, Asia, Europe, or Oceania, to find matching countries.
- **Search by country:** Enter a full or partial country name to find matching records.
- **Export cleaned data to CSV:** Export validated country records to `countries_cleaned.csv`.
- **Exit:** Select option 4 to close the program.

The program displays the following information for each matching country:

- Country name
- Region
- Population
- Capital
- Currency
- Languages

The application also handles invalid menu choices, unavailable search results, and API request errors.


## Week 11: Data Cleaning and CSV Export


The application cleans country records before displaying or exporting them.

### Data Cleaning Decisions

- **Country name:** Records with missing or blank country names are removed.
- **Region:** Missing region values are replaced with `Unknown`.
- **Population:** Population values are converted to integers. Records with missing, invalid, or negative populations are removed.
- **Capital:** Missing capital values are replaced with `Unknown`.
- **Currency:** Missing currency values are replaced with `Unknown`.
- **Languages:** Missing language values are replaced with `Unknown`.

### CSV Export

Cleaned country records are exported to `countries_cleaned.csv`.

The CSV file contains these columns:

- name
- region
- population
- capital
- currency
- languages

The project uses Python's `csv.DictWriter` to write the records and the `os` module to display the saved file location.

## Video Demo

Watch the 2–4 minute demonstration of Country Explorer:

[Watch Week 11 Project Demo](https://youtu.be/oy5Czr30Fe8)

## Testing

Run the data cleaning test script:

```bash
python test_cleaning.py
```