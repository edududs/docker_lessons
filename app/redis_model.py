import datetime

from pydantic import EmailStr, SecretStr
from redis_om import Field, JsonModel

# Importe sua função de conexão singleton!
from core.redis_client import get_om_connection


class User(JsonModel):
    email: EmailStr = Field(index=True)
    password: SecretStr = Field(index=True)
    cpf: str = Field(index=True)
    created_at: datetime.datetime = Field(default_factory=datetime.datetime.now)
    updated_at: datetime.datetime = Field(default_factory=datetime.datetime.now)

    class Meta:
        database = get_om_connection()
        model_key_prefix = "user"
