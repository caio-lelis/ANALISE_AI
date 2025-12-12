from sqlalchemy.orm import Session
from src.usuario_geral import model, schema
from typing import List, Optional
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["pbkdf2_sha256"], deprecated="auto")

class UsuarioService:
    def __init__(self, db: Session):
        self.db = db

    def hash_password(self, password: str) -> str:
        return pwd_context.hash(password)

    def verify_password(self, plain_password: str, hashed_password: str) -> bool:
        return pwd_context.verify(plain_password, hashed_password)
    
    def authenticate_user(self, email: str, senha: str) -> Optional[model.UsuarioGeral]:
        db_user = self.db.query(model.UsuarioGeral).filter(model.UsuarioGeral.email == email).first()
        if not db_user:
            return None
        if not self.verify_password(senha, db_user.senha):
            return None
        return db_user

    def create_user(self, user: schema.UsuarioGeralCreate) -> model.UsuarioGeral:
        db_user = model.UsuarioGeral(
            nome=user.nome,
            email=user.email,
            senha=self.hash_password(user.senha),
            cpf=user.cpf
        )
        self.db.add(db_user)
        self.db.commit()
        self.db.refresh(db_user)
        return db_user

    def get_all_users(self) -> List[model.UsuarioGeral]:
        return self.db.query(model.UsuarioGeral).all()

    def get_user_by_id(self, user_id: int) -> Optional[model.UsuarioGeral]:
        return self.db.query(model.UsuarioGeral).filter(model.UsuarioGeral.id == user_id).first()

    def update_user(self, user_id: int, user_update: schema.UsuarioGeralUpdate) -> Optional[model.UsuarioGeral]:
        db_user = self.get_user_by_id(user_id)
        if not db_user:
            return None

        for var, value in vars(user_update).items():
            if value is not None:
                setattr(db_user, var, value)

        self.db.commit()
        self.db.refresh(db_user)
        return db_user

    def delete_user(self, user_id: int) -> bool:
        db_user = self.get_user_by_id(user_id)
        if not db_user:
            return False

        self.db.delete(db_user)
        self.db.commit()
        return True

    def update_qntd_mencoes_disp(self, user_id: int, valor_adicionado: int) -> Optional[model.UsuarioGeral]:
        db_user = self.get_user_by_id(user_id)
        if not db_user:
            return None

        db_user.qntd_mencoes_disp = db_user.qntd_mencoes_disp +  valor_adicionado
        self.db.commit()
        self.db.refresh(db_user)
        return db_user
    