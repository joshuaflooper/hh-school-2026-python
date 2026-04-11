import pytest

from app.switchboard import Switchboard
from app.users import ForeignUser, LocalUser


def test_register_call_creates_local_and_foreign_users() -> None:
    switchboard = Switchboard()

    active_call = switchboard.register_call(
        "1,Ivan Ivanov,+79990000000,2,John Smith,+15551234567"
    )

    assert isinstance(active_call.caller, LocalUser)
    assert isinstance(active_call.receiver, ForeignUser)
    assert active_call.caller.id == 1
    assert active_call.receiver.id == 2


def test_register_call_counts_active_calls() -> None:
    switchboard = Switchboard()

    switchboard.register_call(
        "1,Ivan Ivanov,+79990000000,2,Petr Petrov,+78880000000"
    )
    switchboard.register_call(
        "3,John Smith,+15551234567,4,Jane Doe,+33123456789"
    )

    assert switchboard.get_active_calls_count() == 2


def test_register_call_counts_calls_between_local_and_foreign_users() -> None:
    switchboard = Switchboard()

    switchboard.register_call(
        "1,Ivan Ivanov,+79990000000,2,John Smith,+15551234567"
    )
    switchboard.register_call(
        "3,Petr Petrov,+78880000000,4,Maria Petrova,+79991112233"
    )
    switchboard.register_call(
        "5,Jane Doe,+33123456789,6,Alex Doe,+442012345678"
    )

    assert switchboard.get_active_calls_count() == 3
    assert switchboard.get_cross_border_calls_count() == 1


def test_is_phone_number_detects_phone_type() -> None:
    switchboard = Switchboard()

    assert not switchboard.is_phone_foreign("+71234567890")
    assert switchboard.is_phone_foreign("+712345")
    '''
    Обычно у каждой страны телефонные номера имеют определённую длину (без учёта кода).
    Допустим, может быть такое, что у какой-то страны код начинается с 7 и состоит из более чем одной цифры.
    Например, +71. (Конечно, такого нет. Но, допустим, может появиться). Пусть номера в этой стране состоят из 4 цифр.
    Тогда, если не проверять длину, то телефонный номер из этой страны может быть определён как российский. 
    (Потому что начинается с +7). Чтобы этого избежать, кроме префикса номера (кода) я проверяю и его длину.
    '''
    assert switchboard.is_phone_foreign("+11234567890")


def test_register_user_registers_right_type_of_user() -> None:
    switchboard = Switchboard()

    local_user = switchboard.register_user(1, "Ivan Ivanov", "+70987654321")
    foreign_user1 = switchboard.register_user(2, "John Smith", "+710293")
    foreign_user2 = switchboard.register_user(3, "Alex Doe", "+440192837465")

    assert isinstance(local_user, LocalUser)
    assert isinstance(foreign_user1, ForeignUser)
    assert isinstance(foreign_user2, ForeignUser)


def test_register_call_raises_error_if_any_id_is_not_numerical() -> None:
    switchboard = Switchboard()

    with pytest.raises(ValueError, match="Caller id must be int"):
        switchboard.register_call("a,Ivan Ivanov,+79990000000,2,John Smith,+15551234567")

    with pytest.raises(ValueError, match="Receiver id must be int"):
        switchboard.register_call("1,Ivan Ivanov,+79990000000,b,John Smith,+15551234567")
