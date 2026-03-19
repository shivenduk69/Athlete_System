from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QMessageBox
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QFont

class LoginScreen(QWidget):
    login_successful = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Athlete System - Login")
        self.resize(400, 300)
        self.setStyleSheet("background-color: #121212; color: white;")

        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignCenter)

        title = QLabel("SYSTEM LOGIN")
        title.setFont(QFont("Inter", 20, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        title.setStyleSheet("color: #4CAF50; margin-bottom: 20px;")
        layout.addWidget(title)

        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Username")
        self.username_input.setStyleSheet("padding: 10px; font-size: 14px; background-color: #1E1E1E; border: 1px solid #333; border-radius: 5px;")
        layout.addWidget(self.username_input)

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Password")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setStyleSheet("padding: 10px; font-size: 14px; background-color: #1E1E1E; border: 1px solid #333; border-radius: 5px;")
        layout.addWidget(self.password_input)

        login_btn = QPushButton("LOGIN")
        login_btn.setStyleSheet("background-color: #4CAF50; color: white; padding: 10px; font-size: 14px; font-weight: bold; border-radius: 5px; margin-top: 10px;")
        login_btn.clicked.connect(self.attempt_login)
        layout.addWidget(login_btn)

        self.setLayout(layout)

    def attempt_login(self):
        username = self.username_input.text()
        password = self.password_input.text()

        # Simple Local Login as specified
        if username == "coach" and password == "1234":
            self.login_successful.emit()
            self.close()
        else:
            QMessageBox.warning(self, "Login Failed", "Invalid username or password.")
