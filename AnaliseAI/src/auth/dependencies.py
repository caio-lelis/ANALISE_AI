from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from src.auth.security import SECRET_KEY, ALGORITHM

# Dois esquemas distintos
oauth2_scheme_user = OAuth2PasswordBearer(tokenUrl="/api/usuarios/login",
                                          scheme_name="user_oauth2")
oauth2_scheme_admin = OAuth2PasswordBearer(tokenUrl="/api/admin/login",
                                           scheme_name="admin_oauth2")

def get_current_user_id(token: str = Depends(oauth2_scheme_user)) -> int:
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: int = payload.get("user_id")
        if user_id is None or payload.get("is_admin"):
            raise HTTPException(status_code=401, detail="Invalid token for user")
        return user_id
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

def get_current_admin(token: str = Depends(oauth2_scheme_admin)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        if not payload.get("is_admin"):
            raise HTTPException(status_code=403, detail="Not authorized as admin")
        return payload
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
