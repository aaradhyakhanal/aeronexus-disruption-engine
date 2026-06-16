import requests
from datetime import datetime

MINIMUM_CONNECTION_TIME_MINUTES = 40

def fetch_live_flights():
    print("🛰️ Connecting to OpenSky Network Live API...")
    
    # Geographical bounding box roughly covering the Nordic region tracking zone
    # lat_min, lat_max, lon_min, lon_max
    params = {
        "lamin": 59.0,
        "lamax": 61.5,
        "lomin": 23.0,
        "lomax": 26.5
    }
    
    url = "https://opensky-network.org/api/states/all"
    
    try:
        response = requests.get(url, params=params, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            states = data.get("states", [])
            print(f"✅ Successfully ingested {len(states)} live aircraft signatures in tracking zone.\n")
            return states
        else:
            print(f"❌ API Error: Received status code {response.status_code}")
            return []
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Network Error: Could not connect to flight tracking server. Details: {e}")
        return []

def parse_live_traffic():
    live_aircraft = fetch_live_flights()
    
    print("=== LIVE HEL-VANTAA HUB TRAFFIC ANALYSIS ===")
    if not live_aircraft:
        print("No active flight vectors captured in this sweep.")
        return
        
    # OpenSky data format returns a list of vectors.
    # index 0 = ICAO 24-bit address, index 1 = Callsign, index 2 = Country of origin, index 5 = Longitude, index 6 = Latitude
    for aircraft in live_aircraft[:5]:  # Let's inspect the first 5 active planes for tracking
        callsign = aircraft[1].strip() if aircraft[1] else "UNKNOWN"
        country = aircraft[2]
        longitude = aircraft[5]
        latitude = aircraft[6]
        
        print(f"✈️ Aircraft Tracker Reference: {callsign}")
        print(f"   Origin Country: {country}")
        print(f"   Coordinates: Lat {latitude}, Lon {longitude}")
        print("-" * 40)

if __name__ == "__main__":
    parse_live_traffic()