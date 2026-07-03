def check_login(username, password):
    users = {
        "admin": {
            "password": "admin123",
            "role": "Administrator"
        },
        "officer": {
            "password": "officer123",
            "role": "Inventory Officer"
        }
    }

    if username in users and users[username]["password"] == password:
        return users[username]["role"]

    return None