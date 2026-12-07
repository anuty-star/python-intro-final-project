# Country Explorer CLI

Country Explorer is a Python command-line application that retrieves country information from the REST Countries API. Users can search for countries by region or country name and view details such as population, capital, currency, and languages.

## API

This project uses the [REST Countries API](https://restcountries.com/).

The program retrieves country data using the API endpoint:

`https://api.restcountries.com/countries/v5?limit=5`

An API key is required and is read from an environment variable named `RESTCOUNTRIES_API_KEY`.

## Installation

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

4. Set your API key as an environment variable:

   ```bash
   export ### API Key Setup

1. Create a `.env` file in the project folder.
2. Add your API key:

   RESTCOUNTRIES_API_KEY=your_api_key_here

3. Keep the `.env` file private. It is excluded from Git using `.gitignore`.


## Usage

Run the program:

```bash
python main.py
```

The program displays a menu with three options:

1. Search by region
2. Search by country
3. Exit

## CLI Interactions

- **Search by region:** Enter a region name, such as Africa, Asia, Europe, or Oceania, to find matching countries.
- **Search by country:** Enter a full or partial country name to find matching records.
- **Exit:** Select option 3 to close the program.

The program displays the following information for each matching country:

- Country name
- Region
- Population
- Capital
- Currency
- Languages

The application also handles invalid menu choices, unavailable search results, and API request errors.
