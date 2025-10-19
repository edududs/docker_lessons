import datetime
from typing import List

from ninja import Router

from .redis_model import User
from .schemas import UserCreateSchema, UserSchema, UserUpdateSchema

router = Router(tags=["users"])


@router.get("/users", response=List[UserSchema])
def get_users(request):
    """Lista todos os usuários do Redis"""
    try:
        users = User.find().all()
        return [UserSchema(**user.model_dump()) for user in users]
    except Exception as e:
        return {"error": f"{e!s}"}


@router.get("/users/{pk}", response=UserSchema)
def get_user(request, pk: str):
    """Busca um usuário específico por ID"""
    try:
        user = User.get(pk)
        return UserSchema(**user.model_dump())
    except Exception as e:
        return {"error": f"Usuário não encontrado: {e!s}"}


@router.post("/users", response=UserSchema)
def create_user(request, user_data: UserCreateSchema):
    """Cria um novo usuário"""
    try:
        user = User(
            email=user_data.email,
            password=user_data.password,
            cpf=user_data.cpf,
        )
        user.save()
        return UserSchema(**user.model_dump())
    except Exception as e:
        return {"error": f"Erro ao criar usuário: {e!s}"}


@router.put("/users/{pk}", response=UserSchema)
def update_user(request, pk: str, user_data: UserUpdateSchema):
    """Atualiza um usuário existente"""
    try:
        user = User.get(pk)

        # Atualiza apenas campos fornecidos
        if user_data.email:
            user.email = user_data.email
        if user_data.password:
            user.password = user_data.password
        if user_data.cpf:
            user.cpf = user_data.cpf

        user.updated_at = datetime.datetime.now(tz=datetime.UTC)
        user.save()

        return UserSchema(**user.model_dump())
    except Exception as e:
        return {"error": f"Erro ao atualizar usuário: {e!s}"}


@router.delete("/users/{pk}")
def delete_user(request, pk: str):
    """Remove um usuário"""
    try:
        User.delete(pk)
        return {"message": "Usuário removido com sucesso"}
    except Exception as e:
        return {"error": f"Erro ao remover usuário: {e!s}"}


@router.get("/users/search/{email}")
def search_users_by_email(request, email: str):
    """Busca usuários por email usando RedisSearch"""
    try:
        users = User.find(User.email == email).all()
        return [UserSchema(**user.model_dump()) for user in users]
    except Exception as e:
        return {"error": f"Erro na busca: {e!s}"}
