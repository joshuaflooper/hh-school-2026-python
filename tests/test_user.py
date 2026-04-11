import pytest

from app.users import LocalUser
# Проверка на соответствие полей формату прописана в абстрактном классе User, поэтому не важно, какую его реализацию проверять


def test_init_user_with_non_numerical_id_raises_error() -> None:
    with pytest.raises(TypeError, match="User id must be int"):
        user = LocalUser("a", "Ivan Ivanov", "+70987654321")


def test_init_user_with_non_string_fullname_raises_error() -> None:
    with pytest.raises(TypeError, match="User fullname must be str"):
        user = LocalUser(1, 123, "+70987654321")


def test_init_user_with_empty_fullname_raises_error() -> None:
    with pytest.raises(ValueError, match="User fullname cannot be empty"):
        user = LocalUser(1, "", "+70987654321")


def test_init_user_with_fullname_of_invalid_format_raises_error() -> None:
    with pytest.raises(ValueError, match="User fullname must contain only first and last name, each using letters only"):
        user = LocalUser(1, "Ivan", "+70987654321")

    with pytest.raises(ValueError, match="User fullname must contain only first and last name, each using letters only"):
        user = LocalUser(1, "1van Ivanov1337", "+70987654321")

    with pytest.raises(ValueError, match="User fullname must contain only first and last name, each using letters only"):
        user = LocalUser(1, "1van Ivanov", "+70987654321")

    with pytest.raises(ValueError, match="User fullname must contain only first and last name, each using letters only"):
        user = LocalUser(1, "Ivan Ivanov1337", "+70987654321")


def test_init_user_with_non_string_phone_raises_error() -> None:
    with pytest.raises(TypeError, match="User phone must be str"):
        user = LocalUser(1, "Ivan Ivanov", 70987654321)


def test_init_user_with_empty_phone_raises_error() -> None:
    with pytest.raises(ValueError, match="User phone cannot be empty"):
        user = LocalUser(1, "Ivan Ivanov", "")


def test_init_user_with_phone_of_invalid_format_raises_error() -> None:
    with pytest.raises(ValueError, match="User phone must start with a plus and contain only digits"):
        user = LocalUser(1, "Ivan Ivanov", "70987654321")

    with pytest.raises(ValueError, match="User phone must start with a plus and contain only digits"):
        user = LocalUser(1, "Ivan Ivanov", "123abc")

    with pytest.raises(ValueError, match="User phone must start with a plus and contain only digits"):
        user = LocalUser(1, "Ivan Ivanov", "+123abc")
