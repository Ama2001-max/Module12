import requests
import json

def fetch_chuck_norris_joke():
    """
    Fetches a random Chuck Norris joke from the API and prints the joke text.
    """
    api_url = "https://api.chucknorris.io/jokes/random"

    try:

        response = requests.get(api_url)

        response.raise_for_status()


        joke_data = response.json()
        joke_text = joke_data.get("value")


        if joke_text:
            print(joke_text)
        else:
            print("Error: Could not find the joke text in the API response.")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching joke: {e}")
    except json.JSONDecodeError:
        print("Error: Failed to decode JSON response from the API.")

if __name__ == "__main__":
    fetch_chuck_norris_joke()