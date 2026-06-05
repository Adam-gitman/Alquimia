from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.receta import RecetaRespuesta, CalificacionCrear, CalificacionRespuesta
from app.services.receta_service import (
    guardar_receta, obtener_recetas, obtener_receta,
    eliminar_receta, calificar_receta
)
from app.services.llm_service import generar_receta_llm
from app.services.ingrediente_service import obtener_ingredientes
from app.routers.ingredientes import get_usuario_actual

router = APIRouter()

@router.post("/generar", response_model=RecetaRespuesta)
async def generar_receta(
    db: Session = Depends(get_db),
    usuario_id: int = Depends(get_usuario_actual)
):
    ingredientes = obtener_ingredientes(db, usuario_id)
    if not ingredientes:
        raise HTTPException(status_code=400, detail="No tienes ingredientes en tu inventario")
    
    ingredientes_lista = [
        {"nombre": i.nombre, "cantidad": i.cantidad, "unidad": i.unidad}
        for i in ingredientes
    ]
    
    datos_receta = await generar_receta_llm(ingredientes_lista)
    return guardar_receta(db, usuario_id, datos_receta)

@router.get("/", response_model=list[RecetaRespuesta])
def listar_recetas(
    db: Session = Depends(get_db),
    usuario_id: int = Depends(get_usuario_actual)
):
    return obtener_recetas(db, usuario_id)

@router.get("/{receta_id}", response_model=RecetaRespuesta)
def ver_receta(
    receta_id: int,
    db: Session = Depends(get_db),
    usuario_id: int = Depends(get_usuario_actual)
):
    receta = obtener_receta(db, receta_id, usuario_id)
    if not receta:
        raise HTTPException(status_code=404, detail="Receta no encontrada")
    return receta

@router.delete("/{receta_id}")
def borrar_receta(
    receta_id: int,
    db: Session = Depends(get_db),
    usuario_id: int = Depends(get_usuario_actual)
):
    if not eliminar_receta(db, receta_id, usuario_id):
        raise HTTPException(status_code=404, detail="Receta no encontrada")
    return {"mensaje": "Receta eliminada correctamente"}

@router.post("/{receta_id}/calificar", response_model=CalificacionRespuesta)
def calificar(
    receta_id: int,
    datos: CalificacionCrear,
    db: Session = Depends(get_db),
    usuario_id: int = Depends(get_usuario_actual)
):
    calificacion = calificar_receta(db, receta_id, usuario_id, datos.estrellas)
    if not calificacion:
        raise HTTPException(status_code=400, detail="Las estrellas deben ser entre 1 y 5")
    return calificacion