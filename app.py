from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("welcome.html")

@app.route("/weather")
def weather():

    city=request.args.get("city","Ahmedabad")

    geo_url=f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"

    geo_data=requests.get(geo_url).json()

    if "results" not in geo_data:
        weather={
        "city":"--",
        "country":"--",
        "temperature":"--",
        "humidity":"--",
        "feels_like":"--",
        "wind":"--",
        "pressure":"--",
        "hourly_time":["--:--"]*6,
        "hourly_temp":["--"]*6,
        "daily_max":["--"]*7,
        "daily_min":["--"]*7,
        "days":["--"]*7
    }
        return render_template("index.html",weather=weather,error="City not found!")

    place=geo_data["results"][0]

    latitude=place["latitude"]
    longitude=place["longitude"]

    weather_url=(
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={latitude}"
        f"&longitude={longitude}"
        f"&current=temperature_2m,relative_humidity_2m,apparent_temperature,wind_speed_10m,pressure_msl"
        f"&hourly=temperature_2m"
        f"&daily=temperature_2m_max,temperature_2m_min"
        f"&timezone=auto"
    )

    weather_data=requests.get(weather_url).json()

    weather={
        "city":place["name"],
        "country":place["country"],
        "temperature":weather_data["current"]["temperature_2m"],
        "humidity":weather_data["current"]["relative_humidity_2m"],
        "feels_like":weather_data["current"]["apparent_temperature"],
        "wind":weather_data["current"]["wind_speed_10m"],
        "pressure":weather_data["current"]["pressure_msl"],
        "hourly_time":weather_data["hourly"]["time"][:6],
        "hourly_temp":weather_data["hourly"]["temperature_2m"][:6],
        "daily_max":weather_data["daily"]["temperature_2m_max"],
        "daily_min":weather_data["daily"]["temperature_2m_min"],
        "days":weather_data["daily"]["time"]
    }

    return render_template("index.html",weather=weather)

if __name__=="__main__":
    app.run(debug=True)