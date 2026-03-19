import requests
from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QTableWidget, QTableWidgetItem, QPushButton, QHBoxLayout
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

class HistoryPage(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet("background-color: #121212; color: white;")
        layout = QVBoxLayout()
        layout.setContentsMargins(20, 20, 20, 20)

        header_layout = QHBoxLayout()
        title = QLabel("Session History (via FastAPI)")
        title.setFont(QFont("Inter", 24, QFont.Bold))
        title.setStyleSheet("color: #4CAF50;")
        
        self.refresh_btn = QPushButton("Refresh Data")
        self.refresh_btn.setStyleSheet("background-color: #448AFF; color: white; padding: 10px; border-radius: 5px; font-weight: bold;")
        self.refresh_btn.clicked.connect(self.fetch_data)
        
        header_layout.addWidget(title)
        header_layout.addStretch()
        header_layout.addWidget(self.refresh_btn)
        layout.addLayout(header_layout)

        # Table
        self.table = QTableWidget(0, 6)
        self.table.setHorizontalHeaderLabels(["ID", "Timestamp", "HR", "Cadence", "Fatigue", "Hydration"])
        self.table.setStyleSheet("""
            QTableWidget { background-color: #1E1E1E; color: white; border: none; gridline-color: #333; }
            QHeaderView::section { background-color: #333; color: white; padding: 5px; border: none; font-weight: bold; }
        """)
        self.table.horizontalHeader().setStretchLastSection(True)
        layout.addWidget(self.table)

        self.setLayout(layout)

    def fetch_data(self):
        try:
            # Hit the local FastAPI server
            response = requests.get("http://127.0.0.1:8000/history", timeout=2)
            if response.status_code == 200:
                data = response.json().get("data", [])
                self.table.setRowCount(len(data))
                for row_idx, row_data in enumerate(data):
                    self.table.setItem(row_idx, 0, QTableWidgetItem(str(row_data.get("id"))))
                    self.table.setItem(row_idx, 1, QTableWidgetItem(str(row_data.get("timestamp"))))
                    self.table.setItem(row_idx, 2, QTableWidgetItem(str(row_data.get("hr"))))
                    self.table.setItem(row_idx, 3, QTableWidgetItem(str(row_data.get("cadence"))))
                    self.table.setItem(row_idx, 4, QTableWidgetItem(str(row_data.get("fatigue"))))
                    self.table.setItem(row_idx, 5, QTableWidgetItem(str(row_data.get("hydration"))))
        except Exception as e:
            print(f"API Error: {e}")
