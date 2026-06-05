from pydantic import BaseModel
from datetime import datetime

class IngredienteCrear(BaseModel):
    nombre: str
    cantidad: str
    unidad: str

class IngredienteActualizar(BaseModel):
    nombre: str | None = None
    cantidad: str | None = None
    unidad: str | None = None

class IngredienteRespuesta(BaseModel):
    id: int
    nombre: str
    cantidad: str
    unidad: str
    usuario_id: int
    creado_en: datetime

    class Config:
        from_attributes = True