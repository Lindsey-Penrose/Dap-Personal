from dotenv import load_dotenv
import os
import requests
import json

# Load environment variables from .env file
load_dotenv()


# Get the API key from environment variables
api_key = os.getenv('API_KEY')


# Print the API key
# print(api_key)

try:
    response = requests.get(f"https://api.openweathermap.org/data/2.5/weather?q=Taiwan&appid={api_key}")

    data = response.json()

# print(json.dumps(response.json(), indent=2))
#The term "dumps" makes it so that the entire data structure is output

    print(f"Current temp: {data["main"]["temp"]}")
    print(f"Current humidity: {data["main"]["humidity"]}")
    print(f"Description: {data["weather"][0]["description"]}")
    #In the above case, it's nested in an array(which we see after using 'dumps' to see all data),
    # so we need to use the index number 0 to show that that's the index where we need to be looking
except requests.exceptions.RequestException as e:
        print("It puked", e)