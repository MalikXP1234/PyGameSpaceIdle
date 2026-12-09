import hashlib
import json
import os
import re
import secrets


# Currencly the login system does not actually affect the main game due to the login system being a external feature than a main one due to time straints
# However this program will still be used to show what it would look like if it was a full build/demostation

# The Auth is one part of the system. The login screen is another system which works together

GAME_DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "players.json")

# Converts the password into a hash value for security
def _hash(password, salt):
    return hashlib.pbkdf2_hmac("sha256", password.encode(), bytes.fromhex(salt), 200_000).hex()

# Loads the data from the Game File
def _load():

    if not os.path.exists(GAME_DATA_FILE):
        return {}
    
    with open(GAME_DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)


# Open the Game file and adds it to the data
def _save(data):
    tmp = GAME_DATA_FILE + ".tmp"

    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

    os.replace(tmp, GAME_DATA_FILE)

# Gets the paramaters of username and login and checks if its same or not based on the hash value
def log_in(username, password):

    user = _load().get(username.strip().lower())

    if not user or not secrets.compare_digest(user["hash"], _hash(password, user["salt"])):
        return "Wrong username or password"
    return None


def load_progress(username):
    user = _load().get(username.lower(), {})
    return user.get("progress", {})


def save_progress(username, progress):
    data = _load()
    if username.lower() in data:
        data[username.lower()]["progress"] = progress
        _save(data)


# Gets the username and password paramaters and check for validaiton such as length and seeing if its the same password
def sign_up(username, password, confirm):
    """Returns an error message, or None if the account was created."""
    username = username.strip()
    if not re.fullmatch(r"[A-Za-z0-9_]{3,16}", username):
        return "Username: 3-16 letters, numbers or _"
    
    if len(password) < 6:
        return "Password must be at least 6 characters"
    
    if password != confirm:
        return "Passwords do not match"
    
    data = _load()

    if username.lower() in data:
        return "That username is taken"
    
    salt = secrets.token_hex(16)
    data[username.lower()] = {"name": username, "salt": salt, "hash": _hash(password, salt), "progress": {}}
    _save(data)

    return None


