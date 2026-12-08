from app import app


def test_health_aluno_9561():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "ok"
    assert data["aluno_id"] == "aluno-0000"


def test_put_sem_nome_retorna_400():
    client = app.test_client()
    response = client.put("/itens/1", json={"status": "ativo"})
    assert response.status_code == 400
    assert "erro" in response.get_json()
