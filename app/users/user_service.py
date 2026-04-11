from app.users import User, LocalUser, ForeignUser


class UserService:
    def __init__(self) -> None:
        self._registered_users: dict[int, User] = {}


    def register_local_user(self, id: int, fullname: str, phone: str) -> User:
        user = LocalUser(id, fullname, phone)
        
        self.save_user(user)

        return user
    

    def register_foreign_user(self, id: int, fullname: str, phone: str) -> User:
        user = ForeignUser(id, fullname, phone)
        
        self.save_user(user)

        return user
    
    
    def save_user(self, user: User) -> None:
        if user.id in self._registered_users.keys() \
            and self._registered_users[user.id] != user:
            raise ValueError("Another user was already registered with this id")
        self._registered_users[user.id] = user