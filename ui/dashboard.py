import sys
import time
import csv
from datetime import datetime
import pyqtgraph as pg
from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QGridLayout, QFrame, QPushButton, QFileDialog, QComboBox
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

class Dashboard(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Athlete Performance System")
        self.resize(1200, 800)
        self.setStyleSheet("background-color: #121212; color: white;")

        self.session_data = []

        # Time tracking for graph
        self.start_time = time.time()
        self.times = []
        self.hr_data = []
        self.muscle_data = []

        # Main Layout (Horizontal split: Left for metrics, Right for Insights & Graphs)
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)

        # ---------------- LEFT PANEL (METRICS) ----------------
        left_panel = QVBoxLayout()
        
        # Header
        header = QLabel("LIVE DASHBOARD")
        header.setFont(QFont("Inter", 24, QFont.Bold))
        header.setStyleSheet("color: #4CAF50;")
        left_panel.addWidget(header)
        
        # Athlete selection & Export
        controls_layout = QHBoxLayout()
        self.athlete_selector = QComboBox()
        self.athlete_selector.addItems(["Athlete 1 (John Doe)", "Athlete 2 (Jane Smith)", "Athlete 3 (Mike Johnson)"])
        self.athlete_selector.setStyleSheet("background-color: #1E1E1E; color: white; padding: 5px; font-size: 14px; border-radius: 5px;")
        
        self.export_btn = QPushButton("Export CSV")
        self.export_btn.setStyleSheet("background-color: #448AFF; color: white; border-radius: 5px; padding: 10px; font-weight: bold;")
        self.export_btn.clicked.connect(self.export_csv)
        self.export_btn.setFixedWidth(120)

        controls_layout.addWidget(self.athlete_selector)
        controls_layout.addWidget(self.export_btn)
        left_panel.addLayout(controls_layout)

        # Metrics Grid (2 columns)
        metrics_grid = QGridLayout()
        self.hr_card = self.create_metric_card("Heart Rate", "-- bpm", "#FF5252")
        self.cadence_card = self.create_metric_card("Cadence", "-- rpm", "#4CAF50")
        self.speed_card = self.create_metric_card("Speed", "-- km/h", "#448AFF")
        self.stride_card = self.create_metric_card("Stride Length", "-- m", "#FF9800")
        self.gct_card = self.create_metric_card("Ground Contact", "-- ms", "#9C27B0")
        self.muscle_card = self.create_metric_card("Muscle Activity", "-- %", "#00BCD4")

        metrics_grid.addWidget(self.hr_card[0], 0, 0)
        metrics_grid.addWidget(self.cadence_card[0], 0, 1)
        metrics_grid.addWidget(self.speed_card[0], 1, 0)
        metrics_grid.addWidget(self.stride_card[0], 1, 1)
        metrics_grid.addWidget(self.gct_card[0], 2, 0)
        metrics_grid.addWidget(self.muscle_card[0], 2, 1)
        
        left_panel.addLayout(metrics_grid)
        left_panel.addStretch()
        main_layout.addLayout(left_panel, stretch=1)

        # ---------------- RIGHT PANEL (INSIGHTS & GRAPHS) ----------------
        right_panel = QVBoxLayout()

        # Insights Section
        insights_layout = QHBoxLayout()
        self.fatigue_card = self.create_metric_card("Fatigue Level", "-- %", "#FFC107")
        self.hydration_card = self.create_metric_card("Hydration Status", "Waiting...", "#2196F3")
        insights_layout.addWidget(self.fatigue_card[0])
        insights_layout.addWidget(self.hydration_card[0])
        right_panel.addLayout(insights_layout)

        # AI Alert Banner
        self.ai_recommendation = QLabel("Status: Awaiting Sensor Data...")
        self.ai_recommendation.setFont(QFont("Inter", 16, QFont.Bold))
        self.ai_recommendation.setStyleSheet("color: white; padding: 15px; background-color: #333333; border-radius: 5px;")
        self.ai_recommendation.setAlignment(Qt.AlignCenter)
        right_panel.addWidget(self.ai_recommendation)

        # Graphs Section
        self.hr_graph = self.create_graph("ECG / Heart Rate", "BPM", "#FF5252")
        self.hr_line = self.hr_graph.plot(self.times, self.hr_data, pen=pg.mkPen(color='#FF5252', width=2))
        right_panel.addWidget(self.hr_graph)

        self.muscle_graph = self.create_graph("Muscle Activity", "%", "#00BCD4")
        self.muscle_line = self.muscle_graph.plot(self.times, self.muscle_data, pen=pg.mkPen(color='#00BCD4', width=2))
        right_panel.addWidget(self.muscle_graph)

        main_layout.addLayout(right_panel, stretch=2)

        self.setLayout(main_layout)

    def create_metric_card(self, title, default_val, color):
        card = QFrame()
        card.setStyleSheet("background-color: #1E1E1E; border-radius: 10px; padding: 15px;")
        layout = QVBoxLayout(card)
        title_lbl = QLabel(title)
        title_lbl.setFont(QFont("Inter", 12))
        title_lbl.setStyleSheet("color: #AAAAAA;")
        val_lbl = QLabel(default_val)
        val_lbl.setFont(QFont("Inter", 26, QFont.Bold))
        val_lbl.setStyleSheet(f"color: {color};")
        layout.addWidget(title_lbl)
        layout.addWidget(val_lbl)
        return card, val_lbl

    def create_graph(self, title, ylabel, color_hex):
        graph = pg.PlotWidget()
        graph.setBackground('#1E1E1E')
        graph.setTitle(title, color="#FFFFFF", size="12pt")
        graph.setLabel('left', ylabel, color="#AAAAAA", size="10pt")
        graph.setLabel('bottom', 'Time (s)', color="#AAAAAA", size="10pt")
        graph.showGrid(x=True, y=True, alpha=0.3)
        return graph

    def update_data(self, packet):
        """Update metrics and graphs with real sensor data dictionary."""
        hr = packet.get("hr", 0)
        cadence = packet.get("cadence", 0)
        speed = packet.get("speed", 0.0)
        stride_length = packet.get("stride_length", 0.0)
        gct = packet.get("ground_contact", 0)
        muscle = packet.get("muscle_activity", 0)
        fatigue = packet.get("fatigue", 0.0)
        hydration = packet.get("hydration", "Unknown")

        # Update Metrics
        self.hr_card[1].setText(f"{hr} bpm")
        self.cadence_card[1].setText(f"{cadence} rpm")
        self.speed_card[1].setText(f"{speed} km/h")
        self.stride_card[1].setText(f"{stride_length} m")
        self.gct_card[1].setText(f"{gct} ms")
        self.muscle_card[1].setText(f"{muscle} %")
        self.fatigue_card[1].setText(f"{fatigue} %")
        
        # Hydration style logic
        if hydration == "Drink Water!":
            self.hydration_card[1].setText(hydration)
            self.hydration_card[1].setStyleSheet("color: #FF5252;")
        else:
            self.hydration_card[1].setText(hydration)
            self.hydration_card[1].setStyleSheet("color: #2196F3;")

        # Update AI recommendation
        if fatigue > 75:
            self.ai_recommendation.setText("⚡ FATIGUE DETECTED — Reduce intensity immediately!")
            self.ai_recommendation.setStyleSheet("color: white; padding: 15px; background-color: #FF5252; border-radius: 5px;")
        elif fatigue > 50:
            self.ai_recommendation.setText("⚠️ Moderate fatigue — Pace yourself.")
            self.ai_recommendation.setStyleSheet("color: black; padding: 15px; background-color: #FFC107; border-radius: 5px;")
        else:
            self.ai_recommendation.setText("✅ Status: Optimal. Keep going!")
            self.ai_recommendation.setStyleSheet("color: white; padding: 15px; background-color: #4CAF50; border-radius: 5px;")

        # Update graph arrays (keep last 50 points)
        current_t = time.time() - self.start_time
        self.times.append(current_t)
        self.hr_data.append(hr)
        self.muscle_data.append(muscle)

        if len(self.times) > 50:
            self.times.pop(0)
            self.hr_data.pop(0)
            self.muscle_data.pop(0)

        self.hr_line.setData(self.times, self.hr_data)
        self.muscle_line.setData(self.times, self.muscle_data)

        # Store session data
        self.session_data.append({
            "timestamp": datetime.now().strftime("%H:%M:%S"),
            "hr": hr,
            "cadence": cadence,
            "speed": speed,
            "stride_length": stride_length,
            "ground_contact": gct,
            "muscle_activity": muscle,
            "fatigue_score": fatigue,
            "hydration": hydration
        })

    def export_csv(self):
        if not self.session_data:
            return
            
        options = QFileDialog.Options()
        file_path, _ = QFileDialog.getSaveFileName(self, "Save Session Data", "session_data.csv", "CSV Files (*.csv)", options=options)
        if file_path:
            with open(file_path, 'w', newline='') as file:
                writer = csv.DictWriter(file, fieldnames=["athlete", "timestamp", "hr", "cadence", "speed", "stride_length", "ground_contact", "muscle_activity", "fatigue_score", "hydration"])
                writer.writeheader()
                current_athlete = self.athlete_selector.currentText()
                for row in self.session_data:
                    row_data = row.copy()
                    row_data["athlete"] = current_athlete
                    writer.writerow(row_data)
