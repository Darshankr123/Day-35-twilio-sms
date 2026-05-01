import requests
from twilio.rest import Client
import os
# "9f824a6dae42e21bdaa559d3da9db495"
# api_key = "a40b891edd49232e05edb8a422c9b4f9"
ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
api_key = os.getenv("API_KEY")
AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")

client = Client(ACCOUNT_SID,AUTH_TOKEN)

parameters = {
    "lat":43.559070,
    "lon":43.559070,
    "appid":"9f824a6dae42e21bdaa559d3da9db495",
    "cnt":4
}

response = requests.get("https://api.openweathermap.org/data/2.5/forecast",params=parameters)
response.raise_for_status()
data = response.json()
# print(len(data['list']))

weather_ids = [weather_ids["id"] for weather in data["list"] for weather_ids in weather["weather"]]
# for weather in data["list"]:
#     for weather_ids in weather["weather"]:
#         print(weather_ids["id"])

should_bring_umbrella = False

if any (wid < 700 for wid in weather_ids):
    message = client.messages.create(
        body="It's going to rain today, Bring an umbrella",
        from_="+19897093159",
        to="+9195381 53750",
    )

    print(message.status)
