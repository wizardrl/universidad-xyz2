def test_create_student(client):
    response = client.post(
        "/api/v1/students/",
        json={
            "codigo": "EST001",
            "nombres": "Carlos",
            "apellidos": "Ramirez",
            "correo": "carlos@example.com",
            "carrera": "Ingenieria de Sistemas"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["codigo"] == "EST001"
    assert data["nombres"] == "Carlos"
    assert "id" in data


def test_get_students(client):
    client.post(
        "/api/v1/students/",
        json={
            "codigo": "EST002",
            "nombres": "Maria",
            "apellidos": "Lopez",
            "correo": "maria@example.com",
            "carrera": "Ingenieria Civil"
        }
    )

    response = client.get("/api/v1/students/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_student_by_id(client):
    create_response = client.post(
        "/api/v1/students/",
        json={
            "codigo": "EST003",
            "nombres": "Pedro",
            "apellidos": "Torres",
            "correo": "pedro@example.com",
            "carrera": "Administracion"
        }
    )

    student_id = create_response.json()["id"]

    response = client.get(f"/api/v1/students/{student_id}")

    assert response.status_code == 200
    assert response.json()["id"] == student_id


def test_update_student(client):
    create_response = client.post(
        "/api/v1/students/",
        json={
            "codigo": "EST004",
            "nombres": "Ana",
            "apellidos": "Perez",
            "correo": "ana@example.com",
            "carrera": "Contabilidad"
        }
    )

    student_id = create_response.json()["id"]

    response = client.put(
        f"/api/v1/students/{student_id}",
        json={
            "codigo": "EST004",
            "nombres": "Ana Maria",
            "apellidos": "Perez",
            "correo": "ana@example.com",
            "carrera": "Contabilidad"
        }
    )

    assert response.status_code == 200
    assert response.json()["nombres"] == "Ana Maria"


def test_delete_student(client):
    create_response = client.post(
        "/api/v1/students/",
        json={
            "codigo": "EST005",
            "nombres": "Luis",
            "apellidos": "Diaz",
            "correo": "luis@example.com",
            "carrera": "Derecho"
        }
    )

    student_id = create_response.json()["id"]

    response = client.delete(
        f"/api/v1/students/{student_id}"
    )

    assert response.status_code == 204

    get_response = client.get(
        f"/api/v1/students/{student_id}"
    )

    assert get_response.status_code == 404


def test_get_nonexistent_student(client):
    response = client.get(
        "/api/v1/students/00000000-0000-0000-0000-000000000000"
    )

    assert response.status_code == 404


def test_create_student_with_invalid_email(client):
    response = client.post(
        "/api/v1/students/",
        json={
            "codigo": "EST006",
            "nombres": "Carlos",
            "apellidos": "Ramirez",
            "correo": "correo-invalido",
            "carrera": "Ingenieria de Sistemas"
        }
    )

    assert response.status_code == 422