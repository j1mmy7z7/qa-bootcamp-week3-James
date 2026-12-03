from profile_validator import is_notified
import pytest


def test_returns_true_when_notifications_are_enabled():
    user = {
        'id': 1,
        'username': 'user_one',
        'settings': {'notifications': True}
    }
    assert is_notified(user) is True


def test_returns_false_when_settings_is_none():
    user = {
        'id': 2,
        'username': 'user_two',
        'settings': None
    }
    assert is_notified(user) is False


def test_returns_false_when_settings_field_is_absent():
    user = {
        'id': 3,
        'username': 'user_three'
    }
    assert is_notified(user) is False


def test_returns_false_when_notifications_key_is_absent():
    user = {
        'id': 4,
        'username': 'user_four',
        'settings': {'option': 'one'}
    }
    assert is_notified(user) is False



@pytest.mark.parametrize("user, expected", [
    # Notifications enable
    (
        {
            'id': 1,
            'username': 'user_one',
            'settings': {'notifications': True}
        },
        True
    ),
    # Settings is None
    (
        {
            'id': 2,
            'username': 'user_two',
            'settings': None
        },
        False
    ),
    # Settings field is absent
    (
        {
            'id': 3,
            'username': 'user_three'
        },
        False
    ),
    # Notifications key is absent
    (
        {
            'id': 4,
            'username': 'user_four',
            'settings': {'theme': 'dark'}
        },
        False
    ),
])
def test_is_notified(user, expected):
    assert is_notified(user) is expected
