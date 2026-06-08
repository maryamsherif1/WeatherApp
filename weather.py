import urllib.request
import json

API_KEY = "633b45683dafcc4d42f1c86d08c3d056"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"
    try:
        with urllib.request.urlopen(url) as response:
            data = json.loads(response.read().decode())
            
        name = data["name"]
        country = data["sys"]["country"]
        temp = data["main"]["temp"]
        feels_like = data["main"]["feels_like"]
        humidity = data["main"]["humidity"]
        description = data["weather"][0]["description"]
        
        print(f"\n📍 Weather in {name}, {country}")
        print(f"🌡  Temperature: {temp}°C (feels like {feels_like}°C)")
        print(f"💧 Humidity: {humidity}%")
        print(f"☁️  Condition: {description.capitalize()}")
    except Exception as e:
        print("City not found or error occurred. Please try again.")

def main():
    print("===== Weather App =====")
    while True:
        city = input("\nEnter city name (or 'quit' to exit): ")
        if city.lower() == "quit":
            print("Bye!")
            break
        get_weather(city)

main()