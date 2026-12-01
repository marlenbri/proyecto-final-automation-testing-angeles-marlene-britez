import requests


def test_get_users():

    response = requests.get(
        "https://reqres.in/api/users?page=2"
    )

    body = response.json()

    # Validar status code
    assert response.status_code == 200

    # Validar página
    assert body["page"] == 2

    # Validar que existan usuarios
    assert len(body["data"]) > 0