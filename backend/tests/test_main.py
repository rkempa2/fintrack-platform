
def test_root_endpoint(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "Welcome to FinTrack API"
    }


def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {
        "status": "healthy"
    }


def test_invalid_endpoint(client):
    response = client.get("/invalid")

    assert response.status_code == 404
    assert response.json() == {
        "detail": "Not Found"
    }


def test_unsupported_http_method(client):
    response = client.post("/health")

    assert response.status_code == 405
    assert response.json() == {
        "detail": "Method Not Allowed"
    }