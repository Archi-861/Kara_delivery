from dataclasses import dataclass

ROLE_CLIENT = 'client'
ROLE_ADMIN = 'admin'


@dataclass
class User:
    id: int
    email: str
    password_hash: str
    role: str = ROLE_CLIENT
    is_blocked: bool = False