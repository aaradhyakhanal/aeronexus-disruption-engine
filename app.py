import requests
from datetime import datetime, timedelta

MCT_BUFFER_MINUTES = 40

# In an enterprise application, this would pull from a real flight schedule database
connecting_flights_schedule = [
    {
        "flight_number": "AY135",
        "destination": "LHR",  # London Heathrow
        "scheduled_departure": datetime.now() + timedelta(hours=2),
        "available_seats": 5
    },
    {
        "flight_number": "AY143",
        "destination": "FRA",  # Frankfurt
        "scheduled_departure": datetime.now() + timedelta(hours=1),
        "available_seats": 15
    }
]

# Simulating an active high-tier passenger order arriving on an inbound flight
passenger_order = {
    "order_id": "ORD-99X8A",
    "passenger_name": "Aradhya Khanal",
    "tier": "Finnair Plus Gold",
    "inbound_callsign": "FIN8LF", # The live radar plane we want to intercept!
    "final_destination": "LHR",
    "status": "CONFIRMED",
    "assigned_connection": "AY133"  # Missing this due to a delayed arrival
}

def fetch_live_network_data():
    # Fetch data across the Nordic terminal region
    params = {"lamin": 59.5, "lamax": 61.0, "lomin": 24.0, "lomax": 26.0}
    url = "https://opensky-network.org/api/states/all"
    try:
        response = requests.get(url, params=params, timeout=10)
        return response.json().get("states", []) if response.status_code == 200 else []
    except requests.exceptions.RequestException:
        return []

def execute_disruption_pipeline():
    live_traffic = fetch_live_network_data()
    print("=== AERONEXUS REAL-TIME DISRUPTION RESOLUTION ENGAGED ===")
    
    # Track down our passenger's inbound aircraft using the live data stream
    target_aircraft = None
    for aircraft in live_traffic:
        callsign = aircraft[1].strip() if aircraft[1] else ""
        if callsign == passenger_order["inbound_callsign"]:
            target_aircraft = aircraft
            break

    if not target_aircraft:
        print(f"📡 Status: Inbound flight {passenger_order['inbound_callsign']} is not yet in the active tracking zone.")
        return

    # Extract real telemetry positions
    altitude = target_aircraft[7] if target_aircraft[7] else 0
    print(f"🎯 Intercepted Passenger Vector: {passenger_order['inbound_callsign']}")
    print(f"   Current Telemetry Altitude: {int(altitude)} meters")

    # Business Rule: If the aircraft is still flying high close to departure windows, it's heavily delayed
    # For simulation testing, we force a simulated late arrival calculation
    simulated_arrival_time = datetime.now() + timedelta(minutes=90)  # Landing in 1.5 hours
    
    # Calculate if the transfer window breaches the 40-minute threshold
    # Assuming their original connection leaves in 1 hour
    original_departure = datetime.now() + timedelta(hours=1)
    transit_window = original_departure - simulated_arrival_time
    transit_minutes = transit_window.total_seconds() / 60

    print(f"   Calculated Transit Window at Hub: {int(transit_minutes)} minutes")

    if transit_minutes < MCT_BUFFER_MINUTES:
        print("\n❌ CRITICAL: CONNECTION BREACH DETECTED")
        passenger_order["status"] = "DISRUPTED_REBOOKING"
        
        # Scan schedule database for options
        for option in connecting_flights_schedule:
            if option["destination"] == passenger_order["final_destination"] and option["available_seats"] > 0:
                passenger_order["assigned_connection"] = option["flight_number"]
                passenger_order["status"] = "REBOOKED_AUTOMATICALLY"
                break
                
        print(f"--> Resolution: Passenger moved to: {passenger_order['assigned_connection']}")
        print(f"--> Master Order State: {passenger_order['status']}")

if __name__ == "__main__":
    execute_disruption_pipeline()