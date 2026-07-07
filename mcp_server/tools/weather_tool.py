from services.weather_service import WeatherService

weather_service = WeatherService()


def get_weather(city):

    return weather_service.get_weather(city)