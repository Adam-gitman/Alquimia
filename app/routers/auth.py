from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.usuario import UsuarioRegistro, UsuarioLogin, UsuarioRespuesta, Token
from app.services.auth_service import (
    obtener_usuario_por_email,
    registrar_usuario,
    verificar_password,
    crear_token
)

router = APIRouter()

@router.post("/register", response_model=UsuarioRespuesta)
def register(datos: UsuarioRegistro, db: Session = Depends(get_db)):
    usuario_existente = obtener_usuario_por_email(db, datos.email)
    if usuario_existente:
        raise HTTPException(status_code=400, detail="El email ya está registrado")
    return registrar_usuario(db, datos.nombre, datos.email, datos.password)

@router.post("/login", response_model=Token)
def login(datos: UsuarioLogin, db: Session = Depends(get_db)):
    usuario = obtener_usuario_por_email(db, datos.email)
    if not usuario or not verificar_password(datos.password, usuario.password_hash):
        raise HTTPException(status_code=401, detail="Credenciales incorrectas")
    token = crear_token({"sub": str(usuario.id)})
    return {"access_token": token, "token_type": "bearer"}