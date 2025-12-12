from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from src.config.session import Base

class UsuarioPolitico(Base):
    __tablename__ = "usuario_politico"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
    cargo = Column(String(100), nullable=False)
    usr_face = Column(String(150), nullable=False)
    usr_insta = Column(String(150), nullable=False)
    usr_twitter = Column(String(150), nullable=False)
    usr_tiktok = Column(String(150), nullable=False)
    usuario_geral_id = Column(Integer, ForeignKey("usuario_geral.id", ondelete="CASCADE"), nullable=False)

    usuario_geral = relationship("UsuarioGeral", backref="politicos")
