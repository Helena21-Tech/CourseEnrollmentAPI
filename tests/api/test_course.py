def test_create_course(client):
    admin_user = client.post("/users/", json = {"name": "Temitope", "email": "Ogunyemi@gmail.com", "role": "admin"})
    admin_user_id = admin_user.json()["id"]
    response = client.post(f"/courses/?user_id={admin_user_id}", json = {"title": "Basic Dispensing Theory II", "code": "BDT 251"})
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Basic Dispensing Theory II"
    assert data["code"] == "BDT 251"

def test_create_course_missing_code(client):
    response = client.post("/courses/?user_id=1", json = {"title": "Basic Dispensing Theory II"})
    assert response.status_code == 422

def test_create_course_missing_title(client):
    response = client.post("/courses/?user_id=1", json = {"code": "BDT 251"})
    assert response.status_code == 422

def test_create_course_empty_title(client):
    response = client.post("/courses/?user_id=1", json = {"title": " ", "code": "BDT 251"})
    assert response.status_code == 400

def test_create_course_empty_code(client):
    response = client.post("/courses/?user_id=1", json = {"title": "Basic Dispensing Theory II", "code": " "})
    assert response.status_code == 400

def test_create_course_duplicate_code(client):
    response = client.post("/courses/?user_id=1", json = {"title": "Basic Dispensing Theory III", "code": "BDT 251"})
    assert response.status_code == 400

def test_get_courses(client):
    response = client.get("/courses/")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)

def test_get_course(client):
    response = client.get("/courses/1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1

def test_get_course_invalid_id(client):
    response = client.get("/courses/999")
    assert response.status_code == 404

def test_update_course_fully(client):
    response = client.put("/courses/1?user_id=1", json = {"title": "Basic Dispensing Theory III", "code": "BDT 252"})
    assert response.status_code == 200
    data = response.json()["course"]
    assert data["title"] == "Basic Dispensing Theory III"
    assert data["code"] == "BDT 252"

def test_update_course_by_student(client):
    student_user = client.post("/users/", json = {"name": "Temitope", "email": "Ogunyemi@gmail.com", "role": "student"})
    student_user_id = student_user.json()["id"]
    response = client.put(f"/courses/1?user_id={student_user_id}", json = {"title": "Basic Dispensing Theory IV", "code": "BDT 351"})
    assert response.status_code == 403

def test_update_course_invalid_id(client):
    response = client.put("/courses/999?user_id=1", json = {"title": "Basic Dispensing Theory III", "code": "BDT 252"})
    assert response.status_code == 404

def test_delete_course(client):
    response = client.delete("/courses/1?user_id=1")
    assert response.status_code == 204

def test_delete_course_invalid_id(client):
    response = client.delete("/courses/999?user_id=1")
    assert response.status_code == 404