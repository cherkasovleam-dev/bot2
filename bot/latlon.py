from config import GMAIL
from geopy.geocoders import Nominatim

def get_weather(message):

    city = message.text.strip().lower()

    geolocator = Nominatim(user_agent=f"my_weather_bot/1.0 {GMAIL}")

    location = geolocator.geocode(city)

    if location is None:
        s="Город не найден"
        return s

    lat = location.latitude
    lon = location.longitude

    return lat, lon
