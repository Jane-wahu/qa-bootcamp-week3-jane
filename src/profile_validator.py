# User 1: Notifications are enabled
user1 = {
    "id": 1,
    "username": "jane",
    "settings": {
        "notifications": True
    }
}

# User 2: Settings are missing
user2 = {
    "id": 2,
    "username": "dorothy"
}

# User 3: Settings exist but notifications are missing
user3 = {
    "id": 3,
    "username": "sam",
    "settings": {}
}

# User 4: Settings are explicitly None
user4 = {
    "id": 4,
    "username": "alex",
    "settings": None
}

# Check if notifications are enabled
def is_notified(user):
    return (user.get("settings") or {}).get("notifications", False)


# Print the results for all four users
for user in [user1, user2, user3, user4]:
    print(f"{user['username']}: {is_notified(user)}")