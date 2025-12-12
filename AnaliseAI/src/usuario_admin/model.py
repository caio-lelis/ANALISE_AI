from sqlalchemy import Column, Integer, String, Boolean
from src.config.session import Base

class UsuarioAdmin(Base):
    __tablename__ = "usuario_admin"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    email = Column(String(150), unique=True, nullable=False, index=True)
    senha = Column(String(200), nullable=False)
    is_admin = Column(Boolean, default=True)
