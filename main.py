#Assignment 10 — Final Project Part I
#Phase 1: Core Program. Getting the API working.
#Added Phase 2: CLI Tool, set up parameters and changes some wording.
import os
import requests
import sys
from dotenv import load_dotenv
#Load from .env file
load_dotenv()

#Retrieve the API key from environment variables and exit if missing
API_KEY = os.environ.get("RESTCOUNTRIES_API_KEY")

#Define the API endpoint url
url = "https://api.restcountries.com/countries/v5"

limit = 100
offset = 0

def fetch_data():
    #Check for API key before making request
    if not API_KEY:
        print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
        return {}
    headers = {"Authorization": f"Bearer {API_KEY}"}
    params = {"response_fields": "names.common, capitals, region, population", "limit": limit, "offset": offset,}
    #Make the .get request and handle any errors
    try:
        response = requests.get(url, params=params, headers=headers)
        response.raise_for_status()
        data = response.json()
        return data
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return {}

def process_data(data):
    #Get and clean country objects from the API response and use .get to display N/A for countries that don't have a capital instead of crashing.
    cleaned = []
    countries = data.get("data", {}).get("objects", [])
    
    for country in countries:
        names = country.get("names") or {}
        name = names.get("common") or names.get("official") or "Unknown"
        
        capital = "N/A"
        capitals = country.get("capitals") or []
        if capitals:
            capital = capitals[0].get("name") or "N/A"
        
        population = country.get("population", 0)
        if not isinstance(population, int):
            population = 0
        region = country.get("region") or "N/A"

        cleaned.append({"name": name, "capital": capital, "region": region, "population": population})
    return cleaned
def display_results(records):
    #Interactive command-line tool to search and filter country records.
    choice = ""
    while choice != "3":
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            query = input("Search: ").strip().lower()
            matches = [country for country in records if query in country["name"].lower()]
            if matches:
                for country in matches:
                    print(f"{country['name']} — Capital: {country['capital']} | Region: {country['region']} | Population: {country['population']:,}")
            else:
                print("No matching countries found.")

        elif choice == "2":
            region = input("Enter region: ").strip().lower()
            matches = [country for country in records if country["region"].lower() == region]
            #Sort from highest to lowest population.
            matches.sort(key=lambda country:country["population"], reverse=True)
            if matches:
                for country in matches:
                    print(f"{country['name']} | Capital: {country['capital']} | Region: {country['region']} | Population: {country['population']:,}")
            else:
                print("No countries found in that region.")

        elif choice == "3":
            print("Goodbye!")
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


def main():
    data = fetch_data()
    if not data:
        return
    records = process_data(data)
    display_results(records)

if __name__ == "__main__":
    main()
