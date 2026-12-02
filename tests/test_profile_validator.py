import pytest
from profile_validator import is_notified


@pytest.mark.parametrize("user, expected", [
    # TC01: Notifications enabled
    (
        {"id": 1, "username": "jane",
         "settings": {"notifications": True}},
        True
    ),

    # TC02: Missing settings
    (
        {"id": 2, "username": "dorothy"},
        False
    ),

    # TC03: Missing notifications
    (
        {"id": 3, "username": "sam", "settings": {}},
        False
    ),

    # TC04: Notifications disabled
    (
        {"id": 4, "username": "alex",
         "settings": {"notifications": False}},
        False
    )
], ids=[
    "notifications_enabled",
    "missing_settings",
    "missing_notifications",
    "notifications_disabled"
])
def test_profile_notifications(user, expected):
    assert is_notified(user) is expected