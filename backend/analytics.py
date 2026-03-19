def calculate_fatigue(hr, cadence, muscle_activity):
    """
    Analytics engine logic for fatigue score calculation.
    """
    # Simple simulated logic combining HR and muscle activity
    base_fatigue = (hr / 200.0) * 100
    muscle_factor = muscle_activity * 0.5
    cadence_factor = max(0, (100 - cadence) * 0.2)
    
    score = base_fatigue + muscle_factor + cadence_factor
    return round(min(max(score, 0), 100), 1)

def assess_hydration(hr, muscle_activity):
    """
    Simulated hydration assessment.
    """
    if hr > 150 and muscle_activity < 50:
        return "Drink Water!"
    elif hr > 130:
        return "Good"
    else:
        return "Optimal"
