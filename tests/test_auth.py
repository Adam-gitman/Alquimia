from app.services.auth_service import hashear_password, verificar_password, crear_token, verificar_token

def test_hashear_password():
    hash = hashear_password("mi_password")
    assert hash != "mi_password"
    assert len(hash) > 0

def test_verificar_password_correcta():
    hash = hashear_password("mi_password")
    assert verificar_password("mi_password", hash) == True

def test_verificar_password_incorrecta():
    hash = hashear_password("mi_password")
    assert verificar_password("otra_password", hash) == False

def test_crear_y_verificar_token():
    token = crear_token({"sub": "1"})
    payload = verificar_token(token)
    assert payload is not None
    assert payload["sub"] == "1"

def test_verificar_token_invalido():
    resultado = verificar_token("token_falso")
    assert resultado is None