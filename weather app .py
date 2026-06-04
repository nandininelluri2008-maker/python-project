import urllib.request
import json

api_key = "YOUR_API_KEY"

city = input("Enter city name: ")

url = "https://api.openweathermap.org/data/2.5/weather?q=" + city + "&appid=" + api_key + "&units=metric"

response = urllib.request.urlopen(url)

data = json.loads(response.read())

print("\nWeather Information")
print("City:", data["name"])
print("Temperature:", data["main"]["temp"], "°C")
print("Condition:", data["weather"][0]["description"])