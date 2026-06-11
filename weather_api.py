import requests
city = str(input("Enter City Name:\n"))

url_get_cooridnates = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"

response = requests.get(url_get_cooridnates)

data = response.json()

lat = data["results"][0]["latitude"]
lon = data["results"][0]["longitude"]

weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,relative_humidity_2m,weather_code"

response = requests.get(weather_url)

data = response.json()

print(f"Temperature: {data["current"]["temperature_2m"]} {data["current_units"]["temperature_2m"]}")
print(f"Relative Humidity: {data["current"]["relative_humidity_2m"]} {data["current_units"]["relative_humidity_2m"]}")