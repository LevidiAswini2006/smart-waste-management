# location_mapper.py
from geopy.geocoders import Nominatim
import folium

def get_coordinates(address):
    geolocator = Nominatim(user_agent="geoapi")
    location = geolocator.geocode(address)
    return location.latitude, location.longitude

def generate_map(lat, lon, filename="map.html"):
    m = folium.Map(location=[lat, lon], zoom_start=15)
    folium.Marker([lat, lon], tooltip="Waste Here").add_to(m)
    m.save(filename)
