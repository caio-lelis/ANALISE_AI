from typing import Optional
from pydantic import BaseModel

class UsuarioPoliticoBase(BaseModel):
    id: int
    nome: str
    cargo: str
    usr_face: str
    usr_insta: str
    usr_twitter: str
    usr_tiktok: str
    usuario_geral_id: int

    class Config:
        orm_mode = True

class UsuarioPoliticoCreate(BaseModel):
    nome: str
    cargo: str
    usr_face: str
    usr_insta: str
    usr_twitter: str
    usr_tiktok: str

class UsuarioPoliticoUpdate(BaseModel):
    nome: Optional[str] = None
    cargo: Optional[str] = None
    usr_face: Optional[str] = None
    usr_insta: Optional[str] = None
    usr_twitter: Optional[str] = None
    usr_tiktok: Optional[str] = None

