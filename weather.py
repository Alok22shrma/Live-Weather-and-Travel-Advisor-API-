
import requests
import json
import time
from pathlib import Path


GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"

FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

CACHE_FILE = Path(__file__).with_name("weather_cache.json")

CACHE_TIME = 1800


# Load Cache
def load_cache():

    if not CACHE_FILE.exists():
        return {}

    try:
        with open(CACHE_FILE, "r") as file:
            return json.load(file)

    except (OSError, json.JSONDecodeError):
        return {}


# Save Cache
def save_cache(cache):

    with open(CACHE_FILE, "w") as file:
        json.dump(cache, file, indent=4)


# Find City Coordinates
def get_coordinates(city):

    params = {
        "name": city,
        "count": 1,
        "language": "en",
        "format": "json"
    }

    response = requests.get(
        GEOCODING_URL,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    if not data.get("results"):
        raise ValueError("City not found")

    location = data["results"][0]

    return (
        location["latitude"],
        location["longitude"],
        location["name"],
        location.get("country", "")
    )


# Get Weather Forecast
def get_forecast(latitude, longitude):

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": (
            "temperature_2m_max,"
            "temperature_2m_min,"
            "precipitation_probability_max"
        ),
        "forecast_days": 3,
        "timezone": "auto"
    }

    response = requests.get(
        FORECAST_URL,
        params=params,
        timeout=10
    )

    response.raise_for_status()

    data = response.json()

    daily = data["daily"]

    forecast = []

    for i in range(3):

        day = {
            "date": daily["time"][i],
            "max_temp": daily["temperature_2m_max"][i],
            "min_temp": daily["temperature_2m_min"][i],
            "rain": daily["precipitation_probability_max"][i]
        }

        forecast.append(day)

    return forecast


# Travel Advice
def get_advice(rain, temperature):

    if rain is not None and rain >= 40:
        rain_advice = "Carry an umbrella"

    else:
        rain_advice = "Rain is less likely"

    if temperature is not None and temperature >= 35:
        temp_advice = "Carry water, it may be hot"

    elif temperature is not None and temperature <= 10:
        temp_advice = "Wear warm clothes"

    else:
        temp_advice = "Temperature is moderate"

    return rain_advice + ". " + temp_advice


# Main Weather Function
def get_weather(city):

    cache = load_cache()

    key = city.lower()

    # Check Saved Result
    if key in cache:

        saved = cache[key]

        if time.time() - saved["time"] < CACHE_TIME:
            result = saved["result"].copy()
            result["from_cache"] = True
            return result

    # Get New Data
    latitude, longitude, name, country = get_coordinates(city)

    forecast = get_forecast(latitude, longitude)

    result = {
        "city": name,
        "country": country,
        "forecast": forecast
    }

    # Save Result
    cache[key] = {
        "time": time.time(),
        "result": result
    }

    save_cache(cache)

    result["from_cache"] = False

    return result
