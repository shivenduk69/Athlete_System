from backend.analytics import calculate_fatigue, assess_hydration

def process_sensor_packet(packet):
    """
    Acts as the Processing Engine.
    Takes raw UDP packet and transforms it into the final enriched metric dictionary.
    """
    
    # Extract raw data
    hr = packet.get("hr", 0)
    cadence = packet.get("cadence", 0)
    speed = packet.get("speed", 0.0)
    stride_length = packet.get("stride_length", 0.0)
    ground_contact = packet.get("ground_contact", 0)
    muscle_activity = packet.get("muscle_activity", 0)

    # Use analytics engine to calculate insights
    fatigue_level = calculate_fatigue(hr, cadence, muscle_activity)
    hydration_status = assess_hydration(hr, muscle_activity)

    enriched_data = {
        "hr": hr,
        "cadence": cadence,
        "speed": speed,
        "stride_length": stride_length,
        "ground_contact": ground_contact,
        "muscle_activity": muscle_activity,
        "fatigue": fatigue_level,
        "hydration": hydration_status
    }
    
    return enriched_data
