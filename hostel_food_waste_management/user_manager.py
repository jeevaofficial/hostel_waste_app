import os
import hashlib
import binascii
import pandas as pd

USER_DB = "users.csv"

def hash_password(password):
    """Hash a password for storing."""
    salt = hashlib.sha256(os.urandom(60)).hexdigest().encode('ascii')
    pwdhash = hashlib.pbkdf2_hmac('sha512', password.encode('utf-8'), 
                                salt, 100000)
    pwdhash = binascii.hexlify(pwdhash)
    return (salt + pwdhash).decode('ascii')

def verify_password(stored_password, provided_password):
    """Verify a stored password against one provided by user."""
    salt = stored_password[:64]
    stored_password = stored_password[64:]
    pwdhash = hashlib.pbkdf2_hmac('sha512', 
                                  provided_password.encode('utf-8'), 
                                  salt.encode('ascii'), 
                                  100000)
    pwdhash = binascii.hexlify(pwdhash).decode('ascii')
    return pwdhash == stored_password

def load_users():
    if os.path.exists(USER_DB):
        return pd.read_csv(USER_DB)
    return pd.DataFrame(columns=["username", "password", "full_name", "role", "email"])

def save_users(df):
    df.to_csv(USER_DB, index=False)

def register_user(username, password, full_name, role="student", email=""):
    df = load_users()
    if username in df["username"].values:
        return False, "Username already exists."
    
    hashed_pwd = hash_password(password)
    new_user = pd.DataFrame([{
        "username": username,
        "password": hashed_pwd,
        "full_name": full_name,
        "role": role,
        "email": email
    }])
    df = pd.concat([df, new_user], ignore_index=True)
    save_users(df)
    return True, "User registered successfully."

def authenticate_user(username, password):
    df = load_users()
    user_row = df[df["username"] == username]
    if user_row.empty:
        return None
    
    stored_pwd = user_row.iloc[0]["password"]
    if verify_password(stored_pwd, password):
        return {
            "username": username,
            "full_name": user_row.iloc[0]["full_name"],
            "role": user_row.iloc[0]["role"],
            "email": user_row.iloc[0]["email"]
        }
    return None

# Seed Admin User if not exists
def seed_admin():
    df = load_users()
    if "admin" not in df["username"].values:
        register_user("admin", "admin123", "Venum Admin", "admin", "admin@hostel.com")

seed_admin()
