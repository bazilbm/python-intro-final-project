# Lesson 10 — Final Project Part 1: Country Explorer CLI 

Interactive program that connects to the live API Rest Countries and cleans and structures the records, and provides an interactive menu to search and filter countries.

## API

This project uses the [REST_Countries](https://api.restcountries.com/countries/v5) API.

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/bazilbm/python-intro-final-project.git
   cd python-intro-final-project
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # macOS/Linux
   # .venv\Scripts\activate       # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt

4. Set up you API key:
Create a `.env` file in the root project folder (next to `main.py`) and add your REST Countries API key:
   ```env
   RESTCOUNTRIES_API_KEY=your_api_key_here
   ```

## Usage

```bash
python main.py
```

When the program runs, it fetches all the countries from the API (limit can be set as this one is 100). It Parses the JSON into a list of dictionaries, each with these keys: name, capital, region, and population. It displays the menu in a while loop and asked the user to choose an option.

## CLI Interactions

The Country Explorer CLI supports:

1. **Search by name:** Prompts for a partial or full country name (case-insensitive) and displays matching countries along with their capital, region, and formatted population.
2. **Filter by region:** Prompts for a geographic region (e.g., `Asia`, `Americas`, `Europe`, `Africa`, `Oceania`) and lists all matching countries sorted from highest to lowest population.
3. **Quit:** Exits the program cleanly.

Invalid menu choices or searches with no matches display a clear message without crashing.
