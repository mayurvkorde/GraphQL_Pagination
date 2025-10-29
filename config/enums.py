from enum import Enum

class UserEnum(str, Enum):
    ID = "id"
    Email = "email"
    Name = "name"
    Address = "address"

class SortOrder(str, Enum):
    ASC = "asc"
    DESC = "desc"