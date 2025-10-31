import requests


API_KEY = "9025d2993fbcacac6b50516c39fa1d83"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"


def get_weather_data():
    """
    Asks the user for a city name, fetches the current weather,
    and prints the description and temperature in Celsius.
    """

    city_name = input("Enter the name of a city: ")


    complete_url = f"{BASE_URL}?q={city_name}&appid={API_KEY}&units=metric"

    try:

        response = requests.get(complete_url)
        data = response.json()


        if data.get("cod") == 200:



            temperature_celsius = data['main']['temp']


            weather_description = data['weather'][0]['description']


            print(f"\nWeather in {city_name.title()}:")
            print(f"Condition: {weather_description.capitalize()}")
            print(f"Temperature: {temperature_celsius}°C")

        else:

            print(f"\nERROR: Could not find weather data for '{city_name}'. Please check the city name and try again.")

    except requests.exceptions.RequestException as e:

        print(f"\nAn error occurred while connecting to the weather service: {e}")


if __name__ == "__main__":
    get_weather_data()