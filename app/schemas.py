import datetime
from typing import Optional

from ninja import Schema
from pydantic import EmailStr, SecretStr


class UserSchema(Schema):
    pk: str
    email: EmailStr
    password: SecretStr
    cpf: str
    created_at: datetime.datetime
    updated_at: datetime.datetime


class UserCreateSchema(Schema):
    email: EmailStr
    password: SecretStr
    cpf: str


class UserUpdateSchema(Schema):
    email: Optional[EmailStr] = None
    password: Optional[SecretStr] = None
    cpf: Optional[str] = None
