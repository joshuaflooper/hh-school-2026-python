from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(slots=True)
class User(ABC):
    id: int
    fullname: str
    phone: str

    def __post_init__(self) -> None:
        if not isinstance(self.id, int):
            raise TypeError("User id must be int")
        if not isinstance(self.fullname, str):
            raise TypeError("User fullname must be str")
        if not self.fullname.strip():
            raise ValueError("User fullname cannot be empty")
        name_parts_list = self.fullname.split() # Разделим имя на части только один раз, так как это занимает O(n)
        if len(name_parts_list) != 2 or not str.isalpha(name_parts_list[0]) or not str.isalpha(name_parts_list[1]):
            raise ValueError("User fullname must contain only first and last name, each using letters only")
        if not isinstance(self.phone, str):
            raise TypeError("User phone must be str")
        if not self.phone.strip():
            raise ValueError("User phone cannot be empty")
        if self.phone[0] != '+' or not str.isdigit(self.phone[1:]):
            raise ValueError("User phone must start with a plus and contain only digits")
        
        
    @classmethod
    @abstractmethod
    def user_type(cls) -> str:
        """Return the user type."""
