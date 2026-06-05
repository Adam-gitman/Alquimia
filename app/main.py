from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.routers import auth, ingredientes, recetas
import app.models

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Generador de Recetas con IA",
    description="API para gestionar ingredientes y generar recetas usando LLM",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="static"), name="static")

app.include_router(auth.router, prefix="/auth", tags=["Autenticación"])
app.include_router(ingredientes.router, prefix="/ingredientes", tags=["Ingredientes"])
app.include_router(recetas.router, prefix="/recetas", tags=["Recetas"])

@app.get("/")
def root():
    return {"mensaje": "API de Generador de Recetas funcionando ✅"}