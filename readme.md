
# Live Weather and Travel Advisor

## 1. Project Overview

The Live Weather and Travel Advisor is a Python-based
application that provides a real 3-day weather forecast
for any supported city.

It uses the free Open-Meteo API to retrieve weather data
and provides simple travel advice based on temperature
and rain probability.

No API key or account is required.

## 2. Objectives

- To retrieve live weather information.
- To search for any supported city.
- To display a 3-day weather forecast.
- To provide useful travel recommendations.
- To handle internet and API errors.
- To save weather results for 30 minutes.

## 3. Technologies Used

- Programming Language: Python 3
- HTTP Library: Requests
- Data Format: JSON
- API: Open-Meteo
- IDE: Visual Studio Code

## 4. Project Structure

Project_6/
|
|-- weather.py
|-- main.py
|-- weather_cache.json
|-- README.md

Note: weather_cache.json is created automatically
after the first successful weather search.

## 5. APIs Used

### Geocoding API

https://geocoding-api.open-meteo.com/v1/search

Purpose:
Finds the latitude and longitude of a city.

### Weather Forecast API

https://api.open-meteo.com/v1/forecast

Purpose:
Provides daily maximum temperature, minimum
temperature, and precipitation probability.

## 6. Main Features

1. Search weather by city name.
2. Get city latitude and longitude.
3. Display a 3-day forecast.
4. Show maximum temperature.
5. Show minimum temperature.
6. Display rain probability.
7. Provide travel advice.
8. Handle unknown cities.
9. Handle slow API responses.
10. Handle internet connection errors.
11. Save results in a JSON cache.
12. Reuse saved results for 30 minutes.

## 7. Travel Advice Logic

If rain probability is 40% or higher:
Carry an umbrella or raincoat.

If temperature is 35°C or higher:
Carry water and take care in the heat.

If temperature is 10°C or lower:
Wear warm clothes.

Otherwise:
Temperature is moderate for outdoor plans.

## 8. Installation

Step 1: Install Python 3.

Step 2: Open the project folder in VS Code.

Step 3: Open the terminal.

Step 4: Install Requests:

pip install requests

## 9. Execution

Run the following command:

python main.py

Enter a city name, for example:

Ludhiana
Delhi
London

Type exit to close the application.

## 10. Error Handling

The application handles:

- Unknown city names.
- Internet connection errors.
- API request failures.
- Server timeout errors.
- Invalid or incomplete API responses.
- JSON cache reading errors.

## 11. Cache Management

The application stores the latest successful
weather result in weather_cache.json.

The saved result is reused for 30 minutes.

After 30 minutes, a new API request is made.

## 12. Conclusion

The Live Weather and Travel Advisor demonstrates
how Python can connect to public APIs to retrieve
real-world information.

It provides practical experience with API integration,
JSON handling, functions, exception handling, and
file handling.
