from __future__ import annotations

from dataclasses import dataclass

from app.users import User, UserService


LOCAL_PHONE_PREFIX = "+7"
LOCAL_PHONE_MAIN_PART_LENGTH = 10 # без учёта плюса и кода страны 


@dataclass(slots=True)
class ActiveCall:
    caller: User
    receiver: User

    @property
    def is_cross_border(self) -> bool:
        return type(self.caller) is not type(self.receiver)


class Switchboard:
    def __init__(self) -> None:
        self._active_calls: list[ActiveCall] = []
        self._user_service = UserService()
        self.cross_border_calls_qty = 0
 

    def register_call(self, raw_call: str) -> ActiveCall:
        caller_id, caller_name, caller_phone, receiver_id, receiver_name, receiver_phone = raw_call.split(',')

        if not str.isdigit(caller_id):
            raise ValueError("Caller id must be int")
        if not str.isdigit(receiver_id):
            raise ValueError("Receiver id must be int")
        caller_id, receiver_id = int(caller_id), int(receiver_id)
    
        caller = self.register_user(int(caller_id), caller_name, caller_phone)
        receiver = self.register_user(int(receiver_id), receiver_name, receiver_phone)

        call = ActiveCall(caller, receiver)
        self._active_calls.append(call)

        if call.is_cross_border:
            self.cross_border_calls_qty += 1
        
        return call


    def register_user(self, id: int, fullname: str, phone: str) -> User:
        if self.is_phone_foreign(phone):
            user = self._user_service.register_foreign_user(id, fullname, phone)
        else:
            user = self._user_service.register_local_user(id, fullname, phone)

        return user


    def get_active_calls_count(self) -> int:
        return len(self._active_calls) 
        '''
        Выполняется за О(1), т.к. длина списка хранится как поле где-то внутри него, а не вычисляется каждый раз
        '''


    def get_cross_border_calls_count(self) -> int:
        return self.cross_border_calls_qty 
        '''
        Выполняется за О(1), т.к. количество международных звонком мы храним как поле и инкрементим
        при обнаружении нового звонка с участием иностранного пользователя, а не вычисляем каждый раз
        '''


    @classmethod    
    def is_phone_foreign(cls, number: str) -> bool:
        if number[:2] == LOCAL_PHONE_PREFIX \
            and len(number) == LOCAL_PHONE_MAIN_PART_LENGTH + len(LOCAL_PHONE_PREFIX):
            return False
        
        return True