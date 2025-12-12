from pydantic import BaseModel, EmailStr

class UsuarioAdminBase(BaseModel):
    nome: str
    email: EmailStr

class UsuarioAdminCreate(UsuarioAdminBase):
    senha: str

class UsuarioAdminOut(UsuarioAdminBase):
    id: int
    is_admin: bool

    class Config:
        orm_mode = True
