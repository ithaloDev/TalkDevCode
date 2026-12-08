import jwt
from typing import Annotated
from uuid import UUID
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.core.uow import UnitOfWork
from app.core.database import SessionFactory
from app.core.config import settings
from .model import User
from .repository import UserRepository
from .service import UserService

from .roles import UserRole

oauth2_scheme = HTTPBearer()

def get_uow() -> UnitOfWork:
    return UnitOfWork(session_factory=SessionFactory)

def get_user_service(uow: UnitOfWork = Depends(get_uow)) -> UserService:
    return UserService(uow)

async def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(oauth2_scheme)],
    uow: UnitOfWork = Depends(get_uow)
) -> User:
    token: str = credentials.credentials
    
    try:
        payload = jwt.decode(token, settings.JWT_SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])
        user_id: str = payload.get("user_id", "")
        if not user_id:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Token inválido"
            )
            
        async with uow:
            user_repo = uow.get_repository(UserRepository)
            user = await user_repo.get_by_id(UUID(user_id))
            if user is None:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Usuário não encontrado ou inativo"
                )
            return user
        
    except (jwt.PyJWTError, ValueError):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Não foi possível validar as credenciais"
        )
    
    
    
def require_roles(*allowed_roles: UserRole):
    async def role_checker(current_user: User = Depends(get_current_user)) -> User:
        
        if current_user.role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Você não possui permissão para realizar esta operação.",
            )

        return current_user

    return role_checker


require_admin = require_roles(UserRole.ADMIN)

require_staff = require_roles(
    UserRole.MODERATOR,
    UserRole.ADMIN,
)