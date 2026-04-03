from io import BytesIO
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}

def test_post_user():
    img_data = BytesIO(b"fake image data")
    r = client.post("/users", data={
        "name": "test", "email": "testuser@email.com"},
        files={"avatar": ("avatar.png", img_data, "image/png")})
    assert r.status_code == 201

def test_get_users():
    r = client.get("/users")
    assert r.status_code == 200
    assert isinstance(r.json(), list)

def create_test_user(name, email):
    img_data = BytesIO(b"fake image data")
    client.post("/users", data={
        "name": name,
        "email": email
    }, files={"avatar": ("avatar.png", img_data, "image/png")})

def test_get_user_by_email():
    email = "uniqueuser@email.com"
    create_test_user("unique", email)
    r = client.get(f"/users/{email}")
    assert r.status_code == 200
    assert r.json()["email"] == email