import sqlite3
import hashlib

class SQLiteAuthSystem:
    def __init__(self, db_file="users.db"):
        self.db_file = db_file
        self.init_database()
    
    def init_database(self):
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                is_active BOOLEAN DEFAULT 1
            )
        ''')
        conn.commit()
        conn.close()
    
    def signup(self, username, password, email):
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        try:
            password_hash = hashlib.sha256(password.encode()).hexdigest()
            cursor.execute('''
                INSERT INTO users (username, email, password_hash)
                VALUES (?, ?, ?)
            ''', (username, email, password_hash))
            conn.commit()
            return True, "Signup successful!"
        except sqlite3.IntegrityError:
            return False, "Username or email already exists!"
        finally:
            conn.close()
    
    def login(self, username, password):
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT password_hash FROM users 
            WHERE username = ? AND is_active = 1
        ''', (username,))
        
        result = cursor.fetchone()
        conn.close()
        
        if not result:
            return False, "User not found!"
        
        if result[0] == hashlib.sha256(password.encode()).hexdigest():
            return True, "Login successful!"
        else:
            return False, "Invalid password!"