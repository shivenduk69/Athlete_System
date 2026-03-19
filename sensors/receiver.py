import socket
import json
from PyQt5.QtCore import QThread, pyqtSignal
from backend.processing import process_sensor_packet
from database.db import insert_data

class SensorReceiverThread(QThread):
    data_received = pyqtSignal(dict)

    def __init__(self, port=5005):
        super().__init__()
        self.port = port
        self.running = True

    def run(self):
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.bind(("0.0.0.0", self.port))
        sock.settimeout(1.0) # non-blocking

        print(f"Listening for sensor data on UDP port {self.port}...")
        while self.running:
            try:
                data, _ = sock.recvfrom(1024)
                
                # 1. Receiver gets raw JSON
                raw_packet = json.loads(data)
                
                # 2. Processing + Analytics Engine
                enriched_packet = process_sensor_packet(raw_packet)
                
                # 3. Database System
                insert_data(enriched_packet)
                
                # 4. Trigger UI Update
                self.data_received.emit(enriched_packet)
                
            except socket.timeout:
                continue
            except Exception as e:
                print(f"Error processing packet: {e}")
        
        sock.close()

    def stop(self):
        self.running = False
        self.wait()
