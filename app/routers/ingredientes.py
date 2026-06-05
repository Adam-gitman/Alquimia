from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.ingrediente import IngredienteCrear, IngredienteActualizar, IngredienteRespuesta
from app.services.ingrediente_service import (
    obtener_ingredientes,
    crear_ingrediente,
    actualizar_ingrediente,
    eliminar_ingrediente
)
from app.services.auth_service import verificar_token
from fastapi.security import OAuth2PasswordBearer

router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_usuario_actual(token: str = Depends(oauth2_scheme)):
    payload = verificar_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Token inválido")
    return int(payload["sub"])

@router.get("/", response_model=list[IngredienteRespuesta])
def listar_ingredientes(
    db: Session = Depends(get_db),
    usuario_id: int = Depends(get_usuario_actual)
):
    return obtener_ingredientes(db, usuario_id)

@router.post("/", response_model=IngredienteRespuesta)
def agregar_ingrediente(
    datos: IngredienteCrear,
    db: Session = Depends(get_db),
    usuario_id: int = Depends(get_usuario_actual)
):
    return crear_ingrediente(db, usuario_id, datos.nombre, datos.cantidad, datos.unidad)

@router.put("/{ingrediente_id}", response_model=IngredienteRespuesta)
def editar_ingrediente(
    ingrediente_id: int,
    datos: IngredienteActualizar,
    db: Session = Depends(get_db),
    usuario_id: int = Depends(get_usuario_actual)
):
    ingrediente = actualizar_ingrediente(db, ingrediente_id, usuario_id, datos.model_dump())
    if not ingrediente:
        raise HTTPException(status_code=404, detail="Ingrediente no encontrado")
    return ingrediente

@router.delete("/{ingrediente_id}")
def borrar_ingrediente(
    ingrediente_id: int,
    db: Session = Depends(get_db),
    usuario_id: int = Depends(get_usuario_actual)
):
    if not eliminar_ingrediente(db, ingrediente_id, usuario_id):
        raise HTTPException(status_code=404, detail="Ingrediente no encontrado")
    return {"mensaje": "Ingrediente eliminado correctamente"}