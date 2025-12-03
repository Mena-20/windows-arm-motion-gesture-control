import sys
import json
import hashlib
import os 
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QLineEdit, QPushButton, 
                             QMessageBox, QStackedWidget, QCheckBox)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QPixmap

class AuthSystem:
    """Handles user authentication and data storage"""
    
    def __init__(self, data_file="users.json"):
        self.data_file = data_file
        self.users = self.load_users()
    
    def load_users(self):
        """Load users from JSON file"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except:
                return {}
        return {}
    
    def save_users(self):
        """Save users to JSON file"""
        with open(self.data_file, 'w') as f:
            json.dump(self.users, f, indent=4)
    
    def hash_password(self, password):
        """Hash password for security"""
        return hashlib.sha256(password.encode()).hexdigest()
    
    def signup(self, username, password, email):
        """Register a new user"""
        if username in self.users:
            return False, "Username already exists!"
        
        if len(password) < 6:
            return False, "Password must be at least 6 characters!"
        
        self.users[username] = {
            'password': self.hash_password(password),
            'email': email
        }
        self.save_users()
        return True, "Signup successful!"
    
    def login(self, username, password):
        """Authenticate user"""
        if username not in self.users:
            return False, "Username not found!"
        
        if self.users[username]['password'] != self.hash_password(password):
            return False, "Invalid password!"
        
        return True, "Login successful!"

class LoginPage(QWidget):
    def __init__(self, auth_system, switch_callback):
        super().__init__()
        self.auth_system = auth_system
        self.switch_callback = switch_callback
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Welcome Back!")
        title.setFont(QFont("Arial", 20, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Username
        layout.addWidget(QLabel("Username:"))
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Enter your username")
        layout.addWidget(self.username_input)
        
        # Password
        layout.addWidget(QLabel("Password:"))
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter your password")
        self.password_input.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.password_input)
        
        # Remember me checkbox
        self.remember_me = QCheckBox("Remember me")
        layout.addWidget(self.remember_me)
        
        # Login button
        login_btn = QPushButton("Login")
        login_btn.clicked.connect(self.handle_login)
        login_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 10px;
                font-size: 16px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
        """)
        layout.addWidget(login_btn)
        
        # Switch to signup
        switch_text = QLabel("Don't have an account? <a href='signup'>Sign up</a>")
        switch_text.setAlignment(Qt.AlignCenter)
        switch_text.linkActivated.connect(lambda: self.switch_callback("signup"))
        layout.addWidget(switch_text)
        
        self.setLayout(layout)
    
    def handle_login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text()
        
        if not username or not password:
            QMessageBox.warning(self, "Error", "Please fill in all fields!")
            return
        
        success, message = self.auth_system.login(username, password)
        
        if success:
            QMessageBox.information(self, "Success", message)
            
            # open the main application window
            self.main_window = DecisionTreeWindow(username)
            self.main_window.show()
            self.parent().parent().close()

        else:
            QMessageBox.critical(self, "Error", message)

class SignupPage(QWidget):
    def __init__(self, auth_system, switch_callback):
        super().__init__()
        self.auth_system = auth_system
        self.switch_callback = switch_callback
        self.init_ui()
    
    def init_ui(self):
        layout = QVBoxLayout()
        
        # Title
        title = QLabel("Create Account")
        title.setFont(QFont("Arial", 20, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Username
        layout.addWidget(QLabel("Username:"))
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Choose a username")
        layout.addWidget(self.username_input)
        
        # Email
        layout.addWidget(QLabel("Email:"))
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Enter your email")
        layout.addWidget(self.email_input)
        
        # Password
        layout.addWidget(QLabel("Password:"))
        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Choose a password (min 6 characters)")
        self.password_input.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.password_input)
        
        # Confirm Password
        layout.addWidget(QLabel("Confirm Password:"))
        self.confirm_password_input = QLineEdit()
        self.confirm_password_input.setPlaceholderText("Confirm your password")
        self.confirm_password_input.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.confirm_password_input)
        
        # Terms and Conditions checkbox
        self.terms_checkbox = QCheckBox("I agree to the Terms and Conditions")
        layout.addWidget(self.terms_checkbox)

        
        # Signup button
        signup_btn = QPushButton("Sign Up")
        signup_btn.clicked.connect(self.handle_signup)
        signup_btn.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                padding: 10px;
                font-size: 16px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
        """)
        layout.addWidget(signup_btn)
        
        # Switch to login
        switch_text = QLabel("Already have an account? <a href='login'>Login</a>")
        switch_text.setAlignment(Qt.AlignCenter)
        switch_text.linkActivated.connect(lambda: self.switch_callback("login"))
        layout.addWidget(switch_text)
        
        self.setLayout(layout)
    
    def handle_signup(self):
        username = self.username_input.text().strip()
        email = self.email_input.text().strip()
        password = self.password_input.text()
        confirm_password = self.confirm_password_input.text()
        
        # Validation
        if not all([username, email, password, confirm_password]):
            QMessageBox.warning(self, "Error", "Please fill in all fields!")
            return
        
        if password != confirm_password:
            QMessageBox.warning(self, "Error", "Passwords don't match!")
            return
        
        if not self.terms_checkbox.isChecked():
            QMessageBox.warning(self, "Error", "Please agree to the Terms and Conditions!")
            return
        
        if "@" not in email or "." not in email:
            QMessageBox.warning(self, "Error", "Please enter a valid email address!")
            return
        
        success, message = self.auth_system.signup(username, password, email)
        
        if success:
            QMessageBox.information(self, "Success", message)
            self.switch_callback("login")
            # Clear form
            self.username_input.clear()
            self.email_input.clear()
            self.password_input.clear()
            self.confirm_password_input.clear()
            self.terms_checkbox.setChecked(False)
        else:
            QMessageBox.critical(self, "Error", message)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.auth_system = AuthSystem()
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle("PyQt Auth System")
        self.setGeometry(100, 100, 400, 500)
        self.setFixedSize(400, 500)
        
        # Create stacked widget to switch between pages
        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)
        
        # Create pages
        self.login_page = LoginPage(self.auth_system, self.switch_page)
        self.signup_page = SignupPage(self.auth_system, self.switch_page)
        
        # Add pages to stacked widget
        self.stacked_widget.addWidget(self.login_page)
        self.stacked_widget.addWidget(self.signup_page)
        
        # Start with login page
        self.stacked_widget.setCurrentWidget(self.login_page)
    
    def switch_page(self, page_name):
        """Switch between login and signup pages"""
        if page_name == "login":
            self.stacked_widget.setCurrentWidget(self.login_page)
        elif page_name == "signup":
            self.stacked_widget.setCurrentWidget(self.signup_page)

class WelcomeWindow(QMainWindow):
    """Example main application window after successful login"""
    def __init__(self, username):
        super().__init__()
        self.username = username
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle(f"Welcome - {self.username}")
        self.setGeometry(200, 200, 400, 300)
        
        central_widget = QWidget()
        layout = QVBoxLayout()
        
        welcome_label = QLabel(f"Welcome, {self.username}!")
        welcome_label.setFont(QFont("Arial", 16, QFont.Bold))
        welcome_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(welcome_label)
        
        info_label = QLabel("You have successfully logged in!")
        info_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(info_label)
        
        logout_btn = QPushButton("Logout")
        logout_btn.clicked.connect(self.logout)
        layout.addWidget(logout_btn)
        
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)
    
    def logout(self):
        self.close()
        # Here you would typically show the login window again
        
class DecisionTreeWindow(QMainWindow):
    def __init__(self, username):
        super().__init__()
        self.username = username
        self.setWindowTitle(f"Decision Tree - {self.username}")
        self.setGeometry(250, 250, 400, 350)
        self.class_names = {0: "Iris-setosa", 
                            1: "Iris-versicolor", 
                            2: "Iris-virginica"}

        # Load model
        import joblib
        self.model = joblib.load("iris_decision_tree_model.pkl")

        # Build UI
        central = QWidget()
        layout = QVBoxLayout()

        title = QLabel("Type of Iris Flower Prediction")
        title.setFont(QFont("Arial", 18))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        # Example input fields (you can modify)
        self.input1 = QLineEdit()
        self.input1.setPlaceholderText("Sepal length (cm)")
        layout.addWidget(self.input1)

        self.input2 = QLineEdit()
        self.input2.setPlaceholderText("Sepal width (cm)")
        layout.addWidget(self.input2)

        self.input3 = QLineEdit()
        self.input3.setPlaceholderText("Petal length (cm)")
        layout.addWidget(self.input3)
        
        self.input4 = QLineEdit()
        self.input4.setPlaceholderText("Petal width (cm)")
        layout.addWidget(self.input4)

        # Predict button
        predict_btn = QPushButton("Predict")
        predict_btn.clicked.connect(self.predict)
        layout.addWidget(predict_btn)

        # Output label
        self.output_label = QLabel("")
        self.output_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.output_label)

        central.setLayout(layout)
        self.setCentralWidget(central)

    def predict(self):
        try:
            # Read input values
            val1 = float(self.input1.text())
            val2 = float(self.input2.text())
            val3 = float(self.input3.text())
            val4 = float(self.input4.text())

            # Predict
            result = self.model.predict([[val1, val2, val3, val4]])[0]
            
            flower_name = self.class_names[result]


            self.output_label.setText(f"Prediction: {flower_name}")

        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyleSheet("""
        QMainWindow {
            background-color: #f0f0f0;
        }
        QLineEdit {
            padding: 8px;
            border: 2px solid #ddd;
            border-radius: 4px;
            font-size: 14px;
        }
        QLineEdit:focus {
            border-color: #4CAF50;
        }
        QLabel {
            font-size: 14px;
            margin-top: 10px;
        }
        QCheckBox {
            margin: 10px 0px;
        }
    """)
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec_())