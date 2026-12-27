
import requests

from weather import get_weather, get_advice


def display_weather(result):

    print("\n================================")
    print("     WEATHER TRAVEL ADVISOR")
    print("================================")

    print("City:", result["city"])
    print("Country:", result["country"])

    if result["from_cache"]:
        print("Using saved data (30-minute cache)")
    else:
        print("Using live API data")

    for day in result["forecast"]:

        print("\nDate:", day["date"])

        print(
            "Maximum Temperature:",
            day["max_temp"], "°C"
        )

        print(
            "Minimum Temperature:",
            day["min_temp"], "°C"
        )

        print(
            "Rain Probability:",
            day["rain"], "%"
        )

        advice = get_advice(
            day["rain"],
            day["max_temp"]
        )

        print("Travel Advice:", advice)


def main():

    print("Welcome to Live Weather Advisor")

    while True:

        city = input(
            "\nEnter City Name (or exit): "
        ).strip()

        if city.lower() == "exit":
            print("Thank you!")
            break

        if not city:
            print("Please enter a city name")
            continue

        try:

            result = get_weather(city)

            display_weather(result)

        except ValueError as error:
            print("Error:", error)

        except requests.Timeout:
            print("Server is taking too long. Try again.")

        except requests.ConnectionError:
            print("Internet connection is not available.")

        except requests.RequestException:
            print("Weather API error. Please try again.")

        except (KeyError, TypeError, IndexError):
            print("Weather API returned incomplete data.")


if __name__ == "__main__":
    main()
