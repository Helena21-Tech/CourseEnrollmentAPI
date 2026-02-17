def test_create_user(client):
    response = client.post("/users/", json ={"name": "Divine", "email": "Martins@gmail.com", "role": "student"})
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Divine"
    assert data["email"] == "Martins@gmail.com"
    assert data["role"] == "student"

def test_get_users(client):
    response = client.get("/users/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_get_user(client):
    response = client.get("/users/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1

def test_create_user_invalid_data(client):
    response = client.post("/users/", json ={"name": "Divine", "email": "Martins@gmail.com", "role": "lecturer"} )
    assert response.status_code == 422

def test_create_user_empty_name(client):
    response = client.post("/users/", json ={"name": " ", "email": "Martins@gmail.com", "role": "admin"})
    assert response.status_code == 400

def test_create_user_invalid_email(client):
    response = client.post("/users/", json ={"name": "Divine", "email": "Martins@gmail", "role": "admin"})
    assert response.status_code == 400

