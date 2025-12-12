from sqlalchemy import Column, Integer, String
from src.config.session import Base

class UsuarioGeral(Base):
    __tablename__ = "usuario_geral"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    senha = Column(String, nullable=False)
    cpf = Column(String, unique=True, index=True, nullable=False)
    qntd_mencoes_disp = Column(Integer, default=0)
    qntd_mencoes_total = Column(Integer, default=0)

