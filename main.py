import os
import requests
from dotenv import load_dotenv

# Load .env file
load_dotenv()
API_KEY = os.getenv("OWM_API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city, units):
    params = {"q": city, "appid": API_KEY, "units": units}
    try:
        response = requests.get(BASE_URL, params=params)
        data = response.json()
        if response.status_code != 200:
            print("Error:", data.get("message", "Unknown error"))
            return None
        return data
    except requests.exceptions.RequestException:
        print("Network error. Check internet connection.")
        return None

def display_weather(data, units):
    name = data.get("name", "Unknown")
    country = data.get("sys", {}).get("country", "N/A")
    temp = data.get("main", {}).get("temp", "N/A")
    humid = data.get("main", {}).get("humidity", "N/A")
    wind = data.get("wind", {}).get("speed", "N/A")
    desc = data.get("weather", [{}])[0].get("description", "N/A")

    unit_symbol = "°F" if units == "imperial" else "°C"
    wind_unit = "mph" if units == "imperial" else "m/s"

    print("\n--- Weather Report ---")
    print("Location:", name + ", " + country)
    print("Conditions:", desc)
    print("Temperature:", str(temp) + unit_symbol)
    print("Humidity:", str(humid) + "%")
    print("Wind Speed:", str(wind) + " " + wind_unit)
    print("----------------------\n")

def main():
    if not API_KEY:
        print("Error: No API key found in .env")
        return

    print("=== Simple Weather App ===")

    while True:
        city = input("\nEnter a city name (or type 'exit' to quit): ").strip()
        if city.lower() == "exit":
            print("Goodbye!")
            break

        unit_choice = input("Choose units - (C)elsius or (F)ahrenheit: ").lower()
        units = "metric" if unit_choice == "c" else "imperial"

        data = get_weather(city, units)
        if data:
            display_weather(data, units)

if __name__ == "__main__":
    main()
