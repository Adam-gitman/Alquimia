import json
from sqlalchemy.orm import Session
from app.models.receta import Receta
from app.models.calificacion import Calificacion

def guardar_receta(db: Session, usuario_id: int, datos: dict) -> Receta:
    receta = Receta(
        nombre_plato=datos["nombre_plato"],
        ingredientes_json=json.dumps(datos["ingredientes"], ensure_ascii=False),
        pasos_json=json.dumps(datos["pasos"], ensure_ascii=False),
        tiempo_estimado=datos.get("tiempo_estimado"),
        nivel_dificultad=datos.get("nivel_dificultad"),
        usuario_id=usuario_id
    )
    db.add(receta)
    db.commit()
    db.refresh(receta)
    return receta

def obtener_recetas(db: Session, usuario_id: int):
    return db.query(Receta).filter(Receta.usuario_id == usuario_id).all()

def obtener_receta(db: Session, receta_id: int, usuario_id: int):
    return db.query(Receta).filter(
        Receta.id == receta_id,
        Receta.usuario_id == usuario_id
    ).first()

def eliminar_receta(db: Session, receta_id: int, usuario_id: int) -> bool:
    receta = obtener_receta(db, receta_id, usuario_id)
    if not receta:
        return False
    db.delete(receta)
    db.commit()
    return True

def calificar_receta(db: Session, receta_id: int, usuario_id: int, estrellas: int):
    if estrellas < 1 or estrellas > 5:
        return None
    calificacion = db.query(Calificacion).filter(
        Calificacion.receta_id == receta_id,
        Calificacion.usuario_id == usuario_id
    ).first()
    if calificacion:
        calificacion.estrellas = estrellas
    else:
        calificacion = Calificacion(
            receta_id=receta_id,
            usuario_id=usuario_id,
            estrellas=estrellas
        )
        db.add(calificacion)
    db.commit()
    db.refresh(calificacion)
    return calificacion