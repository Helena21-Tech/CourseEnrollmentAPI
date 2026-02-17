def test_enroll_student(client):
    admin_user = client.post("/users/", json ={ "name": "Gloria", "email": "Tosin@gmail.com", "role": "admin" })
    admin_user_id = admin_user.json()["id"]
    student_user = client.post("/users/", json = {"name": "Isreal", "email": "Oguntade@gmail.com", "role": "student"})
    student_user_id = student_user.json()["id"]
    course = client.post(f"/courses/?user_id={admin_user_id}", json = {"title": "Basic Dispensing Theory II", "code": "BDT 251"})
    course_id = course.json()["id"]
    response = client.post(f"/enrollments/?user_id={student_user_id}", json={"user_id": student_user_id, "course_id": course_id})
    assert response.status_code == 201
    data = response.json()
    assert data["message"] == "Student enrolled successfully"
    assert data["enrollment"]["user_id"] == student_user_id
    assert data["enrollment"]["course_id"] == course_id

def test_enroll_student_by_admin(client):
    response = client.post("/enrollments/?user_id=1", json={"user_id": 2, "course_id": 1})
    assert response.status_code == 403

def test_enroll_student_already_enrolled(client):
    client.post("/enrollments/?user_id=2", json={"user_id": 2, "course_id": 1})
    response = client.post("/enrollments/?user_id=2", json={"user_id": 2, "course_id": 1})
    assert response.status_code == 400

def test_enroll_student_nonexistent_student(client):
    response = client.post("/enrollments/?user_id=999", json={"user_id": 999, "course_id": 1})
    assert response.status_code == 404

def test_enroll_student_nonexistent_course(client):
    response = client.post("/enrollments/?user_id=2", json={"user_id": 2, "course_id": 999})
    assert response.status_code == 404

def test_deregister_student(client):
    response = client.delete("/enrollments/student/2/course/1?user_id=2")
    assert response.status_code == 204

def test_deregister_student_by_admin(client):
    course = client.post(f"/courses/?user_id=1", json = {"title": "Basic Dispensing Theory IV", "code": "BDT 351"})
    course_id = course.json()["id"]
    enrollment = client.post("/enrollments/?user_id=2", json={"user_id": 2, "course_id": course_id})
    response = client.delete(f"/enrollments/student/2/course/{course_id}?user_id=1")
    assert response.status_code == 403

def test_deregister_student_not_enrolled(client):
    response = client.delete("/enrollments/student/2/course/1?user_id=2")
    assert response.status_code == 404


def test_get_student_enrollments(client):
    response = client.get("/enrollments/student/2?user_id=2")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data["enrollments"], list)

def test_get_all_enrollments (client):
    response = client.get("/enrollments/?user_id=1")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data["enrollments"], list)

def test_get_all_enrollments_by_student(client):
    response = client.get("/enrollments/?user_id=2")
    assert response.status_code == 403

def test_get_course_enrollments(client):
    admin_user = client.post("/users/", json ={ "name": "Segun", "email": "Oluwaseyi@gmail.com", "role": "admin" })
    admin_user_id = admin_user.json()["id"]
    student_user = client.post("/users/", json = {"name": "Tayo", "email": "Ogunlola@gmail.com", "role": "student"})
    student_user_id = student_user.json()["id"]
    course = client.post(f"/courses/?user_id={admin_user_id}", json = {"title": "Basic Dispensing Theory V", "code": "BDT 451"})
    course_id = course.json()["id"]
    
    client.post(f"/enrollments/?user_id={student_user_id}", json={"user_id": student_user_id, "course_id": course_id})
    response = client.get(f"/enrollments/course/{course_id}?user_id={admin_user_id}")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data["enrollments"], list)

def test_get_course_enrollments_by_student(client):
    response = client.get("/enrollments/course/1?user_id=2")
    assert response.status_code == 403

def test_force_deregister_student_by_admin(client):
    course = client.post("/courses/?user_id=1", json = {"title": "Basic Dispensing Theory V", "code": "BDT 451-UNIQUE"})
    course_id = course.json()["id"]
    enrollment = client.post("/enrollments/?user_id=2", json={"user_id": 2, "course_id": course_id})
    response = client.delete(f"/enrollments/course/{course_id}/student/2?user_id=1")
    assert response.status_code == 204