import pytest
from fastapi.testclient import TestClient
from sqlmodel import Session, SQLModel, create_engine
from sqlmodel.pool import StaticPool

from main import app, get_session


@pytest.fixture
def client():
    # Fresh in-memory database for every test
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    SQLModel.metadata.create_all(engine)

    def test_session():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = test_session
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_and_list_group(client):
    payload = {"name": "Night Owls", "module": "Algorithms"}
    created = client.post("/groups", json=payload)
    assert created.status_code == 201
    assert client.get("/groups").json() == [{"id": 1, **payload}]


def test_empty_name_is_rejected(client):
    response = client.post("/groups", json={"name": "", "module": "Algorithms"})
    assert response.status_code == 422
