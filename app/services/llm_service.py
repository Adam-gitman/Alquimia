import httpx
import json
from app.config import settings

def generar_prompt(ingredientes: list) -> str:
    lista = ", ".join([f"{i['cantidad']} {i['unidad']} de {i['nombre']}" for i in ingredientes])
    return f"""Eres un chef experto. Con los siguientes ingredientes: {lista}
    
Genera una receta detallada y responde ÚNICAMENTE con un JSON válido con esta estructura exacta:
{{
    "nombre_plato": "nombre del plato",
    "ingredientes": [
        {{"nombre": "ingrediente", "cantidad": "cantidad", "unidad": "unidad"}}
    ],
    "pasos": [
        "paso 1",
        "paso 2"
    ],
    "tiempo_estimado": "30 minutos",
    "nivel_dificultad": "fácil"
}}

No agregues texto antes ni después del JSON."""

def parsear_respuesta(respuesta: str) -> dict:
    respuesta = respuesta.strip()
    if "```json" in respuesta:
        respuesta = respuesta.split("```json")[1].split("```")[0].strip()
    elif "```" in respuesta:
        respuesta = respuesta.split("```")[1].split("```")[0].strip()
    return json.loads(respuesta)

async def generar_receta_llm(ingredientes: list) -> dict:
    prompt = generar_prompt(ingredientes)
    
    async with httpx.AsyncClient(timeout=30.0) as client:
        response = await client.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {settings.OPENROUTER_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": settings.OPENROUTER_MODEL,
                "messages": [
                    {"role": "user", "content": prompt}
                ]
            }
        )
        response.raise_for_status()
        data = response.json()
        contenido = data["choices"][0]["message"]["content"]
        return parsear_respuesta(contenido)