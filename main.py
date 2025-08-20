from skyfield.api import load, Topos
from datetime import datetime

# Load planetary ephemeris data
planets = load('de421.bsp')
earth = planets['earth']

# Define observer location (you can customize this)
# Example: New York City
observer_location = earth + Topos(latitude_degrees=36.830923, longitude_degrees=10.189218)

# Load current time
ts = load.timescale()
now = ts.now()

# List of available planets
planet_names = {
    "1": "Mercury",
    "2": "Venus",
    "3": "Mars",
    "4": "Jupiter",
    "5": "Saturn"
}

# Prompt user for planet selection
print("Select a planet to observe:")
for key, value in planet_names.items():
    print(f"{key}: {value}")
choice = input("Enter number: ")

if choice in planet_names:
    planet_name = planet_names[choice]
    planet = planets[planet_name]
    astrometric = observer_location.at(now).observe(planet)
    alt, az, distance = astrometric.apparent().altaz()

    print(f"\n{planet_name} is currently at:")
    print(f"Altitude: {alt.degrees:.2f}°")
    print(f"Azimuth:  {az.degrees:.2f}°")
else:
    print("Invalid choice.")
