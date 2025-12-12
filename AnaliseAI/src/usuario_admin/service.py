from sqlalchemy.orm import Session
from src.usuario_geral.model import UsuarioGeral
from src.usuario_admin.model import UsuarioAdmin
from src.auth.security import  create_access_token
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

def create_admin(db: Session, nome: str, email: str, senha: str):
    hashed_password = pwd_context.hash(senha)
    admin = UsuarioAdmin(nome=nome, email=email, senha=hashed_password, is_admin=True)
    db.add(admin)
    db.commit()
    db.refresh(admin)
    return admin

def authenticate_admin(db: Session, email: str, senha: str):
    admin = db.query(UsuarioAdmin).filter(UsuarioAdmin.email == email).first()
    if not admin or not pwd_context.verify(senha, admin.senha):
        return None
    return admin

def generate_admin_token(admin: UsuarioAdmin):
    return create_access_token(
        data={"sub": admin.email, "user_id": admin.id, "is_admin": True}
    )
