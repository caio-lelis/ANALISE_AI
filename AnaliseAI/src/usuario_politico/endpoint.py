from src.config.session import SessionLocal
from src.usuario_politico import schema, service
from src.auth.dependencies import get_current_user_id


from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

router = APIRouter(prefix="/politicos", tags=["politicos"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/create", response_model=schema.UsuarioPoliticoBase)
def create_politico(politico: schema.UsuarioPoliticoCreate, db: Session = Depends(get_db), 
                    usuario_geral_id: int = Depends(get_current_user_id)):
    return service.UsuarioPoliticoService(db, usuario_geral_id).create_politico(politico)

@router.get("/all", response_model=List[schema.UsuarioPoliticoBase])
def get_all_politicos(db: Session = Depends(get_db), 
                      usuario_geral_id: int = Depends(get_current_user_id)):
    return service.UsuarioPoliticoService(db, usuario_geral_id).get_all_politicos()

@router.get("/{politico_id}", response_model=schema.UsuarioPoliticoBase)
def get_politico_by_id(politico_id: int, 
                       db: Session = Depends(get_db), 
                       usuario_geral_id: int = Depends(get_current_user_id)):
    db_politico = service.UsuarioPoliticoService(db, usuario_geral_id).get_politico_by_id(politico_id)
    if not db_politico:
        raise HTTPException(status_code=404, detail="Politico not found")
    return db_politico

@router.put("/{politico_id}", response_model=schema.UsuarioPoliticoBase)
def update_politico(politico_id: int, 
                    politico_update: schema.UsuarioPoliticoUpdate, 
                    db: Session = Depends(get_db), 
                    usuario_geral_id: int = Depends(get_current_user_id)):
    db_politico = service.UsuarioPoliticoService(db, usuario_geral_id).update_politico(politico_id, politico_update)
    if not db_politico:
        raise HTTPException(status_code=404, detail="Politico not found")
    return db_politico

@router.delete("/{politico_id}")
def delete_politico(politico_id: int, db: Session = Depends(get_db), usuario_geral_id: int = Depends(get_current_user_id)):
    success = service.UsuarioPoliticoService(db, usuario_geral_id).delete_politico(politico_id)
    if not success:
        raise HTTPException(status_code=404, detail="Politico not found")
    return {"detail": "Politico deleted successfully"}
