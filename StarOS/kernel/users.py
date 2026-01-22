USERS = {
    "root": {"password": "root", "home": "/root", "admin": True},
    "guest": {"password": "guest", "home": "/home/guest", "admin": False}
}

CURRENT_USER = None

def login(username, password):
    global CURRENT_USER
    user = USERS.get(username)
    if user and user["password"] == password:
        CURRENT_USER = username
        print(f"Logged in as {username}")
        return True
    return False
