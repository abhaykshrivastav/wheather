#  import requests
import time

API_KEY = "YOUR_API_KEY"   # replace with your actual key
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"   # temperature in Celsius
    }
    response = requests.get(BASE_URL, params=params)
    data = response.json()
    
    if data.get("cod") != 200:
        print("❌ City not found!")
        return
    
    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    desc = data["weather"][0]["description"].title()
    
    print("\n🌍 Weather Update:")
    print(f"City: {city}")
    print(f"Temperature: {temp}°C")
    print(f"Humidity: {humidity}%")
    print(f"Condition: {desc}")
    print("-" * 40)

def real_time_weather():
    city = input("Enter city name: ")
    print("\nFetching real-time weather...")

    while True:
        get_weather(city)
        time.sleep(10)   # updates every 10 seconds

real_time_weather()
