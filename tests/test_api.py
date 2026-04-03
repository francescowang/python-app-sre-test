from io import BytesIO

# Happy paths
def test_health(client):
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}

def test_post_user(client):
    img_data = BytesIO(b"fake image data")
    r = client.post("/users", data={
        "name": "test", "email": "testuser@email.com"},
        files={"avatar": ("avatar.png", img_data, "image/png")})
    assert r.status_code == 201

def test_get_users(client):
    r = client.get("/users")
    assert r.status_code == 200
    assert isinstance(r.json(), list)

def test_get_user_by_email(client):
    img_data = BytesIO(b"fake image data")
    client.post("/users", data={
        "name": "unique",
        "email": "uniqueuser@email.com"
    }, files={"avatar": ("avatar.png", img_data, "image/png")})
    
    r = client.get("/users/uniqueuser@email.com")
    assert r.status_code == 200
    assert r.json()["email"] == "uniqueuser@email.com"


# Sad paths
def test_get_user_not_found(client):
    """Requesting a non-existent user returns 404."""
    r = client.get("/users/nobody@doesnotexist.com")
    assert r.status_code == 404
    assert r.json() == {"detail": "User not found"}


def test_post_user_missing_fields(client):
    """Missing required form fields should be rejected by validation."""
    img_data = BytesIO(b"fake image data")
    # Missing the 'email' field
    r = client.post("/users", data={
        "name": "Incomplete User"
    }, files={"avatar": ("avatar.png", img_data, "image/png")})
    assert r.status_code == 422  # Unprocessable Entity
    assert "email" in r.text