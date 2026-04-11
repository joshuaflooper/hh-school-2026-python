import pytest

from app.users import UserService, LocalUser, ForeignUser


def test_save_user_raises_error_if_two_different_users_have_same_id() -> None:
    user_service = UserService()

    with pytest.raises(ValueError, match="Another user was already registered with this id"):
        user1 = LocalUser(1, "Ivan Ivanov", "+71234567890")
        user2 = ForeignUser(1, "John Doe", "+10987654321")

        user_service.save_user(user1)
        user_service.save_user(user2)
    