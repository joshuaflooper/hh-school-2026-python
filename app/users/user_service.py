from app.users import User, LocalUser, ForeignUser

class UserService:
    def __init__(self) -> None:
        self._registered_users: dict[int, User] = {}


    def register_local_user(self, id: int, fullname: str, phone: str) -> User:
        user = LocalUser(id, fullname, phone)
        
        self._registered_users[id] = user

        return user
    

    def register_foreign_user(self, id: int, fullname: str, phone: str) -> User:
        user = ForeignUser(id, fullname, phone)
        
        self._registered_users[id] = user

        return user