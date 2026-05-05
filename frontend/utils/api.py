import requests

BASE_URL = "http://127.0.0.1:8000"


def login(username, password):
    response = requests.post(
        f"{BASE_URL}/token",
        data={"username": username, "password": password}
    )
    return response.json()


def get_profile(token):
    headers = {"Authorization": f"Bearer {token}"}

    response = requests.get(
        f"{BASE_URL}/users/me",
        headers=headers
    )
    return response.json()


def upload_file(file, token):
    headers = {"Authorization": f"Bearer {token}"}

    files = {"file": file}

    response = requests.post(
        f"{BASE_URL}/upload",
        files=files,
        headers=headers
    )
    return response.json()