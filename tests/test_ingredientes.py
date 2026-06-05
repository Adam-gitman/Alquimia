from app.services.ingrediente_service import (
    crear_ingrediente, obtener_ingredientes, eliminar_ingrediente
)
from unittest.mock import MagicMock

def test_crear_ingrediente():
    db = MagicMock()
    db.refresh = lambda x: None
    ingrediente = crear_ingrediente(db, 1, "Cebolla", "2", "unidades")
    db.add.assert_called_once()
    db.commit.assert_called_once()

def test_obtener_ingredientes_vacio():
    db = MagicMock()
    db.query().filter().all.return_value = []
    resultado = obtener_ingredientes(db, 1)
    assert resultado == []

def test_eliminar_ingrediente_no_existe():
    db = MagicMock()
    db.query.return_value.filter.return_value.first.return_value = None
    resultado = eliminar_ingrediente(db, 999, 1)
    assert resultado == False