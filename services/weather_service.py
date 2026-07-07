import requests

from config.settings import *


class WeatherService:

    def get_weather(self, city):

        url = (
            f"https://api.openweathermap.org/data/2.5/weather"
            f"?q={city}"
            f"&appid={WEATHER_API_KEY}"
        )

        response = requests.get(url)

        return response.json()