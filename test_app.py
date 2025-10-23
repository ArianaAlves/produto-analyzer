def test_homepage():
    from app import app
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Analisador Inteligente de Produtos" in response.data

