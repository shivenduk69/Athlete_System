import sys
import threading
from PyQt5.QtWidgets import QApplication
from ui.login import LoginScreen
from ui.main_window import MainWindow
from database.db import init_db
from sensors.receiver import SensorReceiverThread
from backend.api import start_api_server

class AthleteApp:
    def __init__(self):
        self.app = QApplication(sys.argv)
        init_db()

        self.login_window = LoginScreen()
        self.main_window = None
        self.receiver = None

        self.login_window.login_successful.connect(self.show_main_window)

    def show_main_window(self):
        # 1. Boot up the UI Router
        self.main_window = MainWindow()
        self.main_window.show()
        
        # 2. Start the UDP Sensor Receiver
        self.receiver = SensorReceiverThread(port=5005)
        # Connect the sensor data to the dashboard inside the stacked widget
        self.receiver.data_received.connect(self.main_window.dashboard_page.update_data)
        self.receiver.start()

        # 3. Spin up internal FastAPI server in daemon thread
        self.api_thread = threading.Thread(target=start_api_server, daemon=True)
        self.api_thread.start()

    def run(self):
        self.login_window.show()
        exit_code = self.app.exec_()
        if self.receiver:
            self.receiver.stop()
        sys.exit(exit_code)

def main():
    system = AthleteApp()
    system.run()

if __name__ == "__main__":
    main()
