from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class Receta(Base):
    __tablename__ = "recetas"

    id = Column(Integer, primary_key=True, index=True)
    nombre_plato = Column(String(200), nullable=False)
    ingredientes_json = Column(Text, nullable=False)
    pasos_json = Column(Text, nullable=False)
    tiempo_estimado = Column(String(50))
    nivel_dificultad = Column(String(50))
    usuario_id = Column(Integer, ForeignKey("usuarios.id"), nullable=False)
    creado_en = Column(DateTime, default=func.now())

    usuario = relationship("Usuario", back_populates="recetas")
    calificaciones = relationship("Calificacion", back_populates="receta")