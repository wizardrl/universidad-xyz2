def test_create_course(client):
    response = client.post(
        "/api/v1/courses/",
        json={
            "codigo": "MAT101",
            "nombre": "Matematica Basica",
            "creditos": 4,
            "docente": "Juan Perez"
        }
    )

    assert response.status_code == 201

    data = response.json()

    assert data["codigo"] == "MAT101"
    assert data["creditos"] == 4
    assert "id" in data


def test_get_courses(client):
    client.post(
        "/api/v1/courses/",
        json={
            "codigo": "MAT102",
            "nombre": "Algebra",
            "creditos": 3,
            "docente": "Maria Lopez"
        }
    )

    response = client.get("/api/v1/courses/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_get_course_by_id(client):
    create_response = client.post(
        "/api/v1/courses/",
        json={
            "codigo": "MAT103",
            "nombre": "Geometria",
            "creditos": 4,
            "docente": "Pedro Torres"
        }
    )

    course_id = create_response.json()["id"]

    response = client.get(f"/api/v1/courses/{course_id}")

    assert response.status_code == 200
    assert response.json()["id"] == course_id


def test_update_course(client):
    create_response = client.post(
        "/api/v1/courses/",
        json={
            "codigo": "MAT104",
            "nombre": "Calculo",
            "creditos": 4,
            "docente": "Ana Perez"
        }
    )

    course_id = create_response.json()["id"]

    response = client.put(
        f"/api/v1/courses/{course_id}",
        json={
            "codigo": "MAT104",
            "nombre": "Calculo Diferencial",
            "creditos": 5,
            "docente": "Ana Perez"
        }
    )

    assert response.status_code == 200
    assert response.json()["nombre"] == "Calculo Diferencial"
    assert response.json()["creditos"] == 5


def test_delete_course(client):
    create_response = client.post(
        "/api/v1/courses/",
        json={
            "codigo": "MAT105",
            "nombre": "Estadistica",
            "creditos": 3,
            "docente": "Luis Diaz"
        }
    )

    course_id = create_response.json()["id"]

    response = client.delete(f"/api/v1/courses/{course_id}")

    assert response.status_code == 204

    get_response = client.get(f"/api/v1/courses/{course_id}")

    assert get_response.status_code == 404


def test_get_nonexistent_course(client):
    response = client.get(
        "/api/v1/courses/00000000-0000-0000-0000-000000000000"
    )

    assert response.status_code == 404


def test_create_course_with_invalid_credits(client):
    response = client.post(
        "/api/v1/courses/",
        json={
            "codigo": "MAT106",
            "nombre": "Fisica",
            "creditos": -2,
            "docente": "Carlos Ramirez"
        }
    )

    assert response.status_code == 422


def test_create_course_with_duplicate_code(client):
    course_data = {
        "codigo": "MAT107",
        "nombre": "Trigonometria",
        "creditos": 3,
        "docente": "Juan Perez"
    }

    first_response = client.post(
        "/api/v1/courses/",
        json=course_data
    )

    second_response = client.post(
        "/api/v1/courses/",
        json={
            **course_data,
            "nombre": "Trigonometria Avanzada"
        }
    )

    assert first_response.status_code == 201
    assert second_response.status_code == 409