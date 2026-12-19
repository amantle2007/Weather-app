import requests


API_key = "3a661d4b525e785263bce4326fed34f4" #API key from openweather

city = input("Enter your city")

api_url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_key}&units=metric"

response = requests.get(api_url)

data = response.json()

#apply conditions from given data

if response.status_code == 200:
     temperature = data["main"]["temp"]
     feels_like = data["main"]["feels_like"]
     humidity = data["main"]["humidity"]
     weather = data["weather"][0]["description"]
     wind_speed = data["wind"]["speed"]

     #Output
     print("     Weather report     ")
     print("Temperature: ", temperature,"degrees C")
     print("Feels like: ", feels_like, "degrees C")
     print("Humiidty: ", humidity, "%")
     print("Weather:", weather)
     print("Wind speed: ", wind_speed, "m/s")