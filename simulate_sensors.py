import sys
import random
import time
import socket
import json

def simulate_sensor():
    sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    target = ("127.0.0.1", 5005)

    print("Sending mock sensor data to UDP port 5005. Press Ctrl+C to stop.")
    try:
        while True:
            # Generate simulated metrics
            hr = random.randint(110, 160)
            cadence = random.randint(70, 100)
            speed = round(random.uniform(10.0, 25.0), 1)
            stride_length = round(random.uniform(1.2, 1.8), 2)
            ground_contact = random.randint(200, 300)
            muscle_activity = random.randint(40, 95)
            fatigue = round(random.uniform(20.0, 85.0), 1)
            hydration = random.choice(["Optimal", "Good", "Drink Water!"])

            packet = {
                "hr": hr,
                "cadence": cadence,
                "speed": speed,
                "stride_length": stride_length,
                "ground_contact": ground_contact,
                "muscle_activity": muscle_activity,
                "fatigue": fatigue,
                "hydration": hydration
            }

            sock.sendto(json.dumps(packet).encode('utf-8'), target)
            print(f"Sent: {packet}")
            time.sleep(1) # send every 1 second
    except KeyboardInterrupt:
        print("Simulation stopped.")
    finally:
        sock.close()

if __name__ == "__main__":
    simulate_sensor()
