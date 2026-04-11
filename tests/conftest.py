import pytest
from starlette.testclient import TestClient

from app import store
from app.main import app


@pytest.fixture(autouse=True)
def clear_store():
    store.reset()
    yield
    store.reset()


@pytest.fixture
def client():
    with TestClient(app) as c:
        yield c
