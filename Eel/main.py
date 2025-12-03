import eel
import json
import os
import hashlib
import joblib

# ---------------------------
# USER AUTH SYSTEM
# ---------------------------
class AuthSystem:
    def __init__(self, data_file="user2.json"):
        self.data_file = data_file
        self.users = self.load_users()

    def load_users(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    return json.load(f)
            except:
                return {}
        return {}

    def save_users(self):
        with open(self.data_file, 'w') as f:
            json.dump(self.users, f, indent=4)

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def signup(self, username, email, password):
        if username in self.users:
            return False, "Username already exists!"

        if len(password) < 6:
            return False, "Password must be at least 6 characters"

        self.users[username] = {
            "email": email,
            "password": self.hash_password(password)
        }

        self.save_users()
        return True, "Signup successful!"

    def login(self, username, password):
        if username not in self.users:
            return False, "Username not found"

        if self.users[username]["password"] != self.hash_password(password):
            return False, "Invalid password"

        return True, "Login successful"


# ---------------------------
# LOAD MODEL
# ---------------------------
model = joblib.load("iris_decision_tree_model.pkl")

label_map = {
    0: "Iris Setosa",
    1: "Iris Versicolor",
    2: "Iris Virginica"
}

auth = AuthSystem()

eel.init("web")


# ---------------------------
# JS redirect function
# ---------------------------
@eel.expose
def start_prediction_page():
    eel.show_prediction_page()


# ---------------------------
# AUTH FUNCTIONS
# ---------------------------
@eel.expose
def attempt_login(username, password):
    success, msg = auth.login(username, password)
    if success:
        start_prediction_page()
    return success, msg


@eel.expose
def attempt_signup(username, email, password):
    return auth.signup(username, email, password)


@eel.expose
def run_prediction(val1, val2, val3, val4):
    try:
        pred = model.predict([[float(val1), float(val2), float(val3), float(val4)]])[0]
        return True, f"You predicted: {label_map[pred]}"
    except Exception as e:
        return False, f"Error: {str(e)}"


eel.start("login.html", size=(500, 600))
