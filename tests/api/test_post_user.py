import requests


def test_post_user():

    payload = {
        "name": "Marlen",
        "job": "QA"
    }

    response = requests.post(
        "https://reqres.in/api/users",
        json=payload
    )

    body = response.json()

    # Validar status code
    assert response.status_code == 201

    # Validar contenido
    assert body["name"] == "Marlen"
    assert body["job"] == "QA"

    # Validar campos generados
    assert "id" in body
    assert "createdAt" in body