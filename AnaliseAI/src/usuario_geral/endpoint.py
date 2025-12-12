from typing import List
from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from src.config.session import SessionLocal
from src.usuario_geral import schema, service
from src.auth.security import create_access_token

router = APIRouter(prefix="/usuarios", tags=["Usuário Geral"])

# --- Dependência de sessão ---
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# --- Autenticação ---
@router.post("/create", response_model=schema.UsuarioGeralBase, summary="Criar novo usuário geral")
def create_user(user: schema.UsuarioGeralCreate, db: Session = Depends(get_db)):
    """Cria um novo usuário geral no sistema."""
    db_user = service.UsuarioService(db).create_user(user)
    if not db_user:
        raise HTTPException(status_code=400, detail="User could not be created")
    return db_user


@router.post("/login", summary="Login de usuário geral")
def login_user(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    """Autentica o usuário geral e retorna um token JWT."""
    db_user = service.UsuarioService(db).authenticate_user(form_data.username, form_data.password)
    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    access_token = create_access_token(data={"sub": db_user.email, "user_id": db_user.id})
    return {"access_token": access_token, "token_type": "bearer"}


# --- Consultas ---
@router.get("/all", response_model=List[schema.UsuarioGeralBase], summary="Listar todos os usuários gerais")
def get_all_users(db: Session = Depends(get_db)):
    """Retorna todos os usuários gerais cadastrados."""
    return service.UsuarioService(db).get_all_users()


@router.get("/{user_id}", response_model=schema.UsuarioGeralBase, summary="Buscar usuário geral por ID")
def get_user_by_id(user_id: int, db: Session = Depends(get_db)):
    """Busca um usuário geral pelo seu ID."""
    db_user = service.UsuarioService(db).get_user_by_id(user_id)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


# --- Atualizações ---
@router.put("/{user_id}", response_model=schema.UsuarioGeralBase, summary="Atualizar dados de usuário geral")
def update_user(user_id: int, user_update: schema.UsuarioGeralUpdate, db: Session = Depends(get_db)):
    """Atualiza os dados de um usuário geral existente."""
    db_user = service.UsuarioService(db).update_user(user_id, user_update)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


@router.patch("/{user_id}/mencoes", response_model=schema.UsuarioGeralBase, summary="Atualizar quantidade de menções disponíveis")
def update_qntd_mencoes_disp(user_id: int, update: schema.UsuarioUpdateMencoes, db: Session = Depends(get_db)):
    """Atualiza a quantidade de menções disponíveis para um usuário geral."""
    db_user = service.UsuarioService(db).update_qntd_mencoes_disp(user_id, update.qntd_mencoes_disp)
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")
    return db_user


# --- Exclusão ---
@router.delete("/{user_id}", summary="Deletar usuário geral")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    """Remove um usuário geral do sistema."""
    success = service.UsuarioService(db).delete_user(user_id)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")
    return {"detail": "User deleted successfully"}
