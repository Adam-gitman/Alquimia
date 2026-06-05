from pydantic import BaseModel
from datetime import datetime

class RecetaRespuesta(BaseModel):
    id: int
    nombre_plato: str
    ingredientes_json: str
    pasos_json: str
    tiempo_estimado: str | None
    nivel_dificultad: str | None
    usuario_id: int
    creado_en: datetime

    class Config:
        from_attributes = True

class CalificacionCrear(BaseModel):
    estrellas: int

class CalificacionRespuesta(BaseModel):
    id: int
    estrellas: int
    receta_id: int
    usuario_id: int

    class Config:
        from_attributes = True