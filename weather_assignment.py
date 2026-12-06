import requests
import json

url = "https://wttr.in/Dhaka?format=j1"

response = requests.get(url)

data = json.loads(response.text)

current = data["current_condition"][0]

city = "Dhaka"

temperature = current["temp_C"]
description = current["weatherDesc"][0]["value"]
humidity = current["humidity"]
wind_speed = current["windspeedKmph"]

print("Weather Information")
print(f"City: {city}")
print(f"Temperature: {temperature}°C")
print(f"Weather: {description}")
print(f"Humidity: {humidity}%")
print(f"Wind Speed: {wind_speed} km/h")