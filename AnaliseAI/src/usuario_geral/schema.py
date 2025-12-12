from typing import Optional
from pydantic import BaseModel, EmailStr

class UsuarioGeralBase(BaseModel):
    id: int
    nome: str
    email: EmailStr
    cpf: str
    qntd_mencoes_disp: int
    qntd_mencoes_total: int

    class Config:
        orm_mode = True

class UsuarioGeralCreate(BaseModel):
    nome: str
    email: EmailStr
    senha: str
    cpf: str

class UsuarioLogin(BaseModel):
    email: EmailStr
    senha: str

class UsuarioGeralUpdate(BaseModel):
    nome: Optional[str] = None
    email: Optional[EmailStr] = None
    senha: Optional[str] = None
    cpf: Optional[str] = None
    qntd_mencoes_disp: Optional[int] = None
    qntd_mencoes_total: Optional[int] = None

    class Config:
        orm_mode = True
        
class UsuarioUpdateMencoes(BaseModel):
    qntd_mencoes_disp: int

class UsuarioGeralOut(BaseModel):
    id: int
    nome: str
    email: EmailStr
    qntd_mencoes_disp: int
    qntd_mencoes_total: int

    class Config:
        orm_mode = True