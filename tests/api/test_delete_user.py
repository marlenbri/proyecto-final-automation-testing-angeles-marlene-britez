import requests


def test_delete_user():

    response = requests.delete(
        "https://reqres.in/api/users/2"
    )

    # Validar código de respuesta
    assert response.status_code == 204