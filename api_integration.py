import json
import requests


def fetch_weather_data():

    url = "https://api.open-meteo.com/v1/forecast"
    
    params = {"latitude": 11.25, "longitude": 75.78, "current_weather": "true"}

    print("Connecting to the weather service...")

    
    try:
        response = requests.get(params=params, url=url, timeout=10)

        
        response.raise_for_status()

    
        data = response.json()
        return data

    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
        return None
    except requests.exceptions.ConnectionError:
        print(
            "Error: Could not connect. Please check your internet connection."
        )
        return None
    except Exception as err:
        print(f"An unexpected error occurred: {err}")
        return None


def display_weather(data):
    
    if not data or "current_weather" not in data:
        print("No weather data available to display.")
        return

    current = data["current_weather"]
    temperature = current["temperature"]
    windspeed = current["windspeed"]
    time = current["time"]

    print("\n" + "=" * 35)
    print("       REAL-TIME WEATHER DATA      ")
    print("=" * 35)
    print(f"Timestamp   : {time}")
    print(f"Temperature : {temperature}°C")
    print(f" Wind Speed  : {windspeed} km/h")
    print("=" * 35)


if __name__ == "__main__":
    weather_data = fetch_weather_data()

    if weather_data:

        display_weather(weather_data)

        
        with open("output_data.json", "w") as json_file:
            json.dump(weather_data, json_file, indent=4)
        print("\n(Saved raw API response to output_data.json)")
    else:
        print("\nFailed to fetch weather data.")