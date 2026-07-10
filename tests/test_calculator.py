import pytest

from app.calculator import add, divide, is_prime, multiply, subtract
from app.main import app


# --- unit tests: pure functions, no network, run in milliseconds ---

def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 3) == 2


def test_multiply():
    assert multiply(4, 3) == 12


def test_divide():
    assert divide(10, 2) == 5


def test_divide_by_zero_raises():
    with pytest.raises(ValueError):
        divide(1, 0)


@pytest.mark.parametrize("n,expected", [(2, True), (17, True), (1, False), (15, False)])
def test_is_prime(n, expected):
    assert is_prime(n) is expected


# --- integration test: hits the Flask app through its test client ---

@pytest.fixture
def client():
    app.config.update(TESTING=True)
    with app.test_client() as c:
        yield c


def test_health_endpoint(client):
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.get_json()["status"] == "ok"


def test_calculate_endpoint(client):
    resp = client.post("/calculate", json={"op": "add", "a": 2, "b": 3})
    assert resp.status_code == 200
    assert resp.get_json()["result"] == 5


def test_calculate_endpoint_unknown_op(client):
    resp = client.post("/calculate", json={"op": "power", "a": 2, "b": 3})
    assert resp.status_code == 400
