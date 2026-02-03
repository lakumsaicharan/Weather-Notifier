api_key = "Your openweathermap api key"
account_sid = "Your Twilio Account Id"
auth_token = "Your Token"
twilio_ph_number = "Your twilio phone number"


import requests
from twilio.rest import Client


parameters = {
    "q":"Your city name",
    "appid":api_key,
    "cnt":4
}
response = requests.get(" https://api.openweathermap.org/data/2.5/forecast",params=parameters)
response.raise_for_status()
data = response.json()
timestamps = data["list"]
weather_data = [timestamps[i]["weather"] for i in range(len(timestamps))]
will_rain = False

for i in weather_data:
    if i[0]["id"]<700:
        will_rain = True
if will_rain:
    client = Client(account_sid, auth_token)
    message = client.messages.create(
        body="it will rain, Bring an umbrella",
        from_=twilio_ph_number,
        to="Your verified Phone Number"
    )
    print(message.status)