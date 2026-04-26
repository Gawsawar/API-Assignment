import requests

BASE_URL = "https://api.open-meteo.com/v1/forecast"


def make_api_call(params, title):
    print("\n" + "=" * 60)
    print(title)
    print("=" * 60)

    try:
        response = requests.get(BASE_URL, params=params)

        if response.status_code != 200:
            print(f"Request failed. Status Code: {response.status_code}")
            print(f"Error Message: {response.text}")
            return

        data = response.json()

        print(f"Latitude: {data.get('latitude')}")
        print(f"Longitude: {data.get('longitude')}")
        print(f"Timezone: {data.get('timezone')}")

        if "current" in data:
            print("\nCurrent Weather:")
            for key, value in data["current"].items():
                print(f"{key}: {value}")

        if "daily" in data:
            print("\nDaily Forecast:")
            dates = data["daily"]["time"]
            max_temps = data["daily"]["temperature_2m_max"]
            min_temps = data["daily"]["temperature_2m_min"]

            for i in range(len(dates)):
                print(f"{dates[i]} | High: {max_temps[i]}°C | Low: {min_temps[i]}°C")

        if "hourly" in data:
            print("\nHourly Temperature - First 5 Results:")
            times = data["hourly"]["time"][:5]
            temps = data["hourly"]["temperature_2m"][:5]

            for time, temp in zip(times, temps):
                print(f"{time}: {temp}°C")

    except requests.exceptions.RequestException as error:
        print(f"Network error: {error}")
    except KeyError as error:
        print(f"Missing expected data in response: {error}")


def main():
# API Call 1: Current weather in Chicago
    make_api_call(
        {
            "latitude": 41.8781,
            "longitude": -87.6298,
            "current": "temperature_2m,wind_speed_10m",
            "timezone": "America/Chicago"
        },

"API Call 1: Current Weather in Chicago"
    )

# API Call 2: 3-day daily forecast in Chicago
    make_api_call(
        {
            "latitude": 41.8781,
            "longitude": -87.6298,
            "daily": "temperature_2m_max,temperature_2m_min",
            "forecast_days": 3,
            "timezone": "America/Chicago"
        },
"API Call 2: 3-Day Forecast in Chicago"
    )

# API Call 3: Hourly temperature in New York
    make_api_call(
        {
            "latitude": 40.7128,
            "longitude": -74.0060,
            "hourly": "temperature_2m",
            "forecast_days": 1,
            "timezone": "America/New_York"
        },
"API Call 3: Hourly Temperature in New York"
    )


if __name__ == "__main__":
    main()
