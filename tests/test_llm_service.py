from app.services.llm_service import generar_prompt, parsear_respuesta
import json

def test_generar_prompt_contiene_ingredientes():
    ingredientes = [{"nombre": "Tomate", "cantidad": "3", "unidad": "unidades"}]
    prompt = generar_prompt(ingredientes)
    assert "Tomate" in prompt
    assert "3" in prompt
    assert "unidades" in prompt

def test_generar_prompt_es_string():
    ingredientes = [{"nombre": "Arroz", "cantidad": "1", "unidad": "taza"}]
    prompt = generar_prompt(ingredientes)
    assert isinstance(prompt, str)
    assert len(prompt) > 0

def test_parsear_respuesta_json_valido():
    respuesta = json.dumps({
        "nombre_plato": "Arroz con leche",
        "ingredientes": [{"nombre": "Arroz", "cantidad": "1", "unidad": "taza"}],
        "pasos": ["Hervir el arroz"],
        "tiempo_estimado": "20 minutos",
        "nivel_dificultad": "fácil"
    })
    resultado = parsear_respuesta(respuesta)
    assert resultado["nombre_plato"] == "Arroz con leche"
    assert len(resultado["pasos"]) == 1

def test_parsear_respuesta_con_markdown():
    datos = {"nombre_plato": "Sopa", "ingredientes": [], "pasos": [], "tiempo_estimado": "10 min", "nivel_dificultad": "fácil"}
    respuesta = f"```json\n{json.dumps(datos)}\n```"
    resultado = parsear_respuesta(respuesta)
    assert resultado["nombre_plato"] == "Sopa"