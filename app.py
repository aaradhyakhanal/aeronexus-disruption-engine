from datetime import datetime

# Define the minimum time required to transfer planes at Helsinki Airport (40 minutes)
MINIMUM_CONNECTION_TIME_MINUTES = 40

# Inbound flight from Asia
inbound_flight = {
    "flight_number": "AY074",
    "origin": "NRT",
    "destination": "HEL",
    "scheduled_arrival": datetime(2026, 6, 16, 15, 0),   # 15:00 (3:00 PM)
    "estimated_arrival": datetime(2026, 6, 16, 15, 45)   # 15:45 (3:45 PM) due to delay
}

# Outbound short-haul connecting flight to Europe
connecting_flight = {
    "flight_number": "AY133",
    "origin": "HEL",
    "destination": "LHR",
    "scheduled_departure": datetime(2026, 6, 16, 16, 15) # 16:15 (4:15 PM)
}

# Customer record matching the modern IATA Order standard
passenger_order = {
    "order_id": "ORD-99X8A",
    "passenger_name": "Aradhya Khanal",
    "tier": "Finnair Plus Gold",
    "connecting_flight_number": "AY133",
    "status": "CONFIRMED"
}

# Operational Math: Calculate the available connection window in minutes
transit_window = connecting_flight["scheduled_departure"] - inbound_flight["estimated_arrival"]
transit_minutes = transit_window.total_seconds() / 60

print("=== AERONEXUS PASSENGER TRANSIT MONITOR ===")
print(f"Passenger: {passenger_order['passenger_name']}")
print(f"Available Connection Window: {int(transit_minutes)} minutes") 

# Disruption Evaluation Core
if transit_minutes < MINIMUM_CONNECTION_TIME_MINUTES:
    print("\n❌ ALERT: MISSED CONNECTION DETECTED")
    
    # Update the modern IATA order status dynamically
    passenger_order["status"] = "DISRUPTED_REBOOK_REQUIRED"
    
    # Append an electronic compensation amenity to their digital profile
    passenger_order["compensation_voucher"] = "HEL_LOUNGE_PASS_25EUR"
    
    print(f"--> System Action: Order status mutated to: {passenger_order['status']}")
    print(f"--> System Action: Appended compensation: {passenger_order['compensation_voucher']}")
else:
    print("\n✅ STATUS: Transit connection window is secure.")