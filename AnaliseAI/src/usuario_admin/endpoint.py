from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from src.config.session import SessionLocal
from src.usuario_admin import service, schema
from src.usuario_geral.schema import UsuarioGeralOut
from src.auth.dependencies import get_current_admin 

router = APIRouter(prefix="/admin", tags=["Admin"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/signup", response_model=schema.UsuarioAdminOut, summary="Criar novo administrador")
def signup_admin(admin: schema.UsuarioAdminCreate, db: Session = Depends(get_db)):
    existing_admin = db.query(service.UsuarioAdmin).filter(service.UsuarioAdmin.email == admin.email).first()
    if existing_admin:
        raise HTTPException(status_code=400, detail="Admin já cadastrado com esse email")
    return service.create_admin(db, admin.nome, admin.email, admin.senha)


@router.post("/login", summary="Login de administrador")
def login_admin(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    admin = service.authenticate_admin(db, form_data.username, form_data.password)
    if not admin:
        raise HTTPException(status_code=401, detail="Credenciais inválidas")
    token = service.generate_admin_token(admin)
    return {"access_token": token, "token_type": "bearer"}

