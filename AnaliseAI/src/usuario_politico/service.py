from sqlalchemy.orm import Session
from typing import List, Optional
from src.usuario_politico import model, schema

class UsuarioPoliticoService:
    def __init__(self, db: Session, usuario_geral_id: int):
        self.db = db
        self.usuario_geral_id = usuario_geral_id

    def create_politico(self, politico: schema.UsuarioPoliticoCreate) -> model.UsuarioPolitico:
        db_politico = model.UsuarioPolitico(
            **politico.dict(),
            usuario_geral_id=self.usuario_geral_id
        )
        self.db.add(db_politico)
        self.db.commit()
        self.db.refresh(db_politico)
        return db_politico

    def get_all_politicos(self) -> List[model.UsuarioPolitico]:
        return self.db.query(model.UsuarioPolitico).filter(
            model.UsuarioPolitico.usuario_geral_id == self.usuario_geral_id
        ).all()

    def get_politico_by_id(self, politico_id: int) -> Optional[model.UsuarioPolitico]:
        return self.db.query(model.UsuarioPolitico).filter(
            model.UsuarioPolitico.id == politico_id,
            model.UsuarioPolitico.usuario_geral_id == self.usuario_geral_id
        ).first()

    def update_politico(self, politico_id: int, politico_update: schema.UsuarioPoliticoUpdate) -> Optional[model.UsuarioPolitico]:
        db_politico = self.get_politico_by_id(politico_id)
        if not db_politico:
            return None

        for var, value in politico_update.dict(exclude_unset=True).items():
            setattr(db_politico, var, value)

        self.db.commit()
        self.db.refresh(db_politico)
        return db_politico

    def delete_politico(self, politico_id: int) -> bool:
        db_politico = self.get_politico_by_id(politico_id)
        if not db_politico:
            return False

        self.db.delete(db_politico)
        self.db.commit()
        return True
