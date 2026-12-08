
import pytest
from profile_validator import is_notified


@pytest.mark.parametrize(
    "user, expected",
    [
        (
            {
                "id": 1,
                "username": "user_one",
                "settings": {"notifications": True},
            },
            True,
        ),
        (
            {
                "id": 2,
                "username": "user_two",
                "settings": None,
            },
            False,
        ),
        (
            {
                "id": 3,
                "username": "user_three",
            },
            False,
        ),
        (
            {
                "id": 4,
                "username": "user_four",
                "settings": {"theme": "dark"},
            },
            False,
        ),
    ],
    ids=["enabled", "none", "absent", "no_key"],
)
def test_is_notified(user, expected):
    assert is_notified(user) is expected
