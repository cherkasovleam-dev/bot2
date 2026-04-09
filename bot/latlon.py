from config import GMAIL
from geopy.geocoders import Nominatim

s=[]

def get_latlon(message):

    city = message.text.strip().lower()

    geolocator = Nominatim(user_agent=f"my_weather_bot/1.0 {GMAIL}")
    timeout = 10
    location = geolocator.geocode(city)

    if location is None:
        return None, None

    else:
        lat, lon=location.latitude, location.longitude

    return lat, lon