import bcrypt
import streamlit as st
from utils.database import read_db, write_db

def hash_password(password: str) -> str:
    """Hashes a password using bcrypt."""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')

def check_password(password: str, hashed: str) -> bool:
    """Checks a password against its hash."""
    return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))

def login_user(username_or_email, password):
    """Authenticates a user and manages session."""
    users = read_db("users.json")
    username_or_email = username_or_email.strip()
    for user in users:
        if user.get("username", "").strip() == username_or_email or user.get("email", "").strip() == username_or_email:
            if check_password(password, user.get("password")):
                st.session_state["logged_in"] = True
                st.session_state["username"] = user.get("username")
                st.session_state["fullname"] = user.get("fullname")
                return True, "Login successful"
            else:
                return False, "Incorrect password."
    return False, "Username or Email not found."

def logout_user():
    """Clears user session."""
    for key in list(st.session_state.keys()):
        del st.session_state[key]

def is_username_taken(username: str) -> bool:
    """Checks if a username already exists."""
    users = read_db("users.json")
    return any(u.get("username") == username for u in users)

def is_email_taken(email: str) -> bool:
    """Checks if an email already exists."""
    users = read_db("users.json")
    return any(u.get("email") == email for u in users)
