from PyQt5.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QStackedWidget
from PyQt5.QtCore import Qt
from ui.dashboard import Dashboard
from ui.history_page import HistoryPage

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Athlete System - Central Hub")
        self.resize(1200, 800)
        self.setStyleSheet("background-color: #121212; color: white;")

        # Central Widget acts as the router container
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # ---------------- SIDEBAR ----------------
        sidebar = QWidget()
        sidebar.setFixedWidth(200)
        sidebar.setStyleSheet("background-color: #1A1A1A; border-right: 1px solid #333;")
        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(10, 20, 10, 20)
        sidebar_layout.setSpacing(10)

        self.btn_dashboard = QPushButton("Live Dashboard")
        self.btn_history = QPushButton("Session History")

        for btn in [self.btn_dashboard, self.btn_history]:
            btn.setStyleSheet("""
                QPushButton {
                    background-color: transparent; 
                    color: #AAAAAA; 
                    text-align: left; 
                    padding: 15px; 
                    font-size: 16px; 
                    border: none;
                    border-radius: 5px;
                }
                QPushButton:hover { background-color: #333; color: white; }
                QPushButton:checked { background-color: #4CAF50; color: white; font-weight: bold; }
            """)
            btn.setCheckable(True)
            sidebar_layout.addWidget(btn)

        sidebar_layout.addStretch()
        main_layout.addWidget(sidebar)

        # ---------------- STACKED WIDGET (ROUTER) ----------------
        self.stacked_widget = QStackedWidget()
        
        # Instantiate Pages
        self.dashboard_page = Dashboard()
        self.history_page = HistoryPage()
        
        # Add to stack
        self.stacked_widget.addWidget(self.dashboard_page)
        self.stacked_widget.addWidget(self.history_page)
        
        main_layout.addWidget(self.stacked_widget)

        # Navigation Logic
        self.btn_dashboard.clicked.connect(lambda: self.switch_page(0, self.btn_dashboard))
        self.btn_history.clicked.connect(lambda: self.switch_page(1, self.btn_history))

        # Default Page
        self.switch_page(0, self.btn_dashboard)

    def switch_page(self, index, active_btn):
        self.stacked_widget.setCurrentIndex(index)
        self.btn_dashboard.setChecked(False)
        self.btn_history.setChecked(False)
        active_btn.setChecked(True)

        if index == 1:
            self.history_page.fetch_data()
