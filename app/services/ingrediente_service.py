from sqlalchemy.orm import Session
from app.models.ingrediente import Ingrediente

def obtener_ingredientes(db: Session, usuario_id: int):
    return db.query(Ingrediente).filter(Ingrediente.usuario_id == usuario_id).all()

def crear_ingrediente(db: Session, usuario_id: int, nombre: str, cantidad: str, unidad: str):
    ingrediente = Ingrediente(
        nombre=nombre,
        cantidad=cantidad,
        unidad=unidad,
        usuario_id=usuario_id
    )
    db.add(ingrediente)
    db.commit()
    db.refresh(ingrediente)
    return ingrediente

def actualizar_ingrediente(db: Session, ingrediente_id: int, usuario_id: int, datos: dict):
    ingrediente = db.query(Ingrediente).filter(
        Ingrediente.id == ingrediente_id,
        Ingrediente.usuario_id == usuario_id
    ).first()
    if not ingrediente:
        return None
    for key, value in datos.items():
        if value is not None:
            setattr(ingrediente, key, value)
    db.commit()
    db.refresh(ingrediente)
    return ingrediente

def eliminar_ingrediente(db: Session, ingrediente_id: int, usuario_id: int):
    ingrediente = db.query(Ingrediente).filter(
        Ingrediente.id == ingrediente_id,
        Ingrediente.usuario_id == usuario_id
    ).first()
    if not ingrediente:
        return False
    db.delete(ingrediente)
    db.commit()
    return True