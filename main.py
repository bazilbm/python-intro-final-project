#Assignment 10 — Final Project Part I
#Phase 1: Core Program. Getting the API working.
import os
import requests
from dotenv import load_dotenv
#Load from .env file
load_dotenv()

url = "https://api.restcountries.com/countries/v5"

def fetch_data():
    #Fetch data from the API to return a list of dictionaries.
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
    if not api_key:
        print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
        return []
#Retrieve the API key from environment variables.
    headers = {"Authorization": f"Bearer {api_key}"}
    params = {"response_fields": "names.common,capitals,region,population",
              "limit": 100,
              "offset": 0,}
    try:
        response = requests.get(url, params=params, headers=headers)
        response.raise_for_status()
        data = response.json()
        return data.get("data", {}).get("objects", [])
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []
#Process the fields I want to return as a list of dictionaries.
def process_data(records):
    if not records:
        return []
    cleaned = []
    for country in records:
        names = country.get("names") or {}
        name = names.get("common") or names.get("official") or "Unknown"

        capitals = country.get("capitals") or []
        capital = capitals[0].get("name") or "N/A" if capitals else "N/A"

        population = country.get("population", 0)
        if not isinstance(population, int):
            population = 0

        region = country.get("region") or "N/A"

        cleaned.append({
            "name": name,
            "capital": capital,
            "region": region,
            "population": population,})
    return cleaned

#def display_results(results):
    #pass

def main():
    countries = fetch_data()
    print(f"Fetched {len(countries)} countries.")
    if countries:
        print("Sample record:", countries[0])

if __name__ == "__main__":
     main()