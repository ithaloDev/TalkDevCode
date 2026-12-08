from uuid import UUID

from pydantic import AfterValidator, BaseModel, ConfigDict, EmailStr, Field
from typing import Annotated, List

from app.modules.users.roles import UserRole
from app.modules.posts.schema import PostActivityResponse
from app.modules.comments.schema import CommentActivityResponse
import re


def validate_username(value: str) -> str:
    USERNAME_REGEX = re.compile(r"^[A-Za-z0-9_@!]+\Z")
    formated = value.strip()

    if len(formated) < 3:
        raise ValueError("O nome de usuário deve possuir no mínimo 3 caracteres")
    if len(formated) > 50:
        raise ValueError("O nome de usuário deve possuir no máximo 50 caracteres")
    if not USERNAME_REGEX.fullmatch(formated):
        raise ValueError("O nome de usuário deve conter apenas letras, números, caracteres especiais")

    return formated

def validate_password_byte_length(value: str) -> str:
    if len(value) < 8:
        raise ValueError("A senha deve possuir no mínimo 8 caracteres")
    if len(value.encode("utf-8")) > 70:
        raise ValueError("A senha deve possuir no máximo 70 caracteres")
    return value

Username = Annotated[str, AfterValidator(validate_username), Field(examples=["example"])]
Password = Annotated[str, AfterValidator(validate_password_byte_length), Field(examples=["example@123"])]

class UserCreateRequest(BaseModel):
    username: Username
    email: EmailStr
    password: Password


class UserLoginRequest(BaseModel):
    username: Username
    password: Password


class UserResponse(BaseModel):
    id: UUID
    username: str
    email: str
    role: UserRole

    model_config = ConfigDict(
        from_attributes=True,
        json_schema_extra={
            "examples": [
                {
                    "id": "3fa85f64-5717-4562-b3fc-2c963f66afa6",
                    "username": "example",
                    "email": "example@example.com",
                    "role": "user"
                }
            ]
        },
    )
    
class UserActivityMeta(BaseModel):
    id: UUID
    username: str
    
    model_config = ConfigDict(from_attributes=True)
    
class UserActivityResponse(BaseModel):
    user: UserActivityMeta
    posts: List[PostActivityResponse]
    comments: List[CommentActivityResponse]


class UserRoleUpdate(BaseModel):
    role: UserRole


class TokenResponse(BaseModel):
    access_token: str
