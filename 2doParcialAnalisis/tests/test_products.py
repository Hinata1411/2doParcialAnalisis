# tests/test_products.py
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import create_app
from app.api.deps import get_db
from app.models.product import Base


# ---- Config BD de pruebas (SQLite local) ----
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    future=True,
)
TestingSessionLocal = sessionmaker(
    autocommit=False, autoflush=False, bind=engine, future=True
)


@pytest.fixture(autouse=True)
def setup_db():
    """Crea/dropea el esquema para cada test para aislarlos."""
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


@pytest.fixture
def client():
    """Crea la app y sobreescribe la dependencia de DB para usar la de pruebas."""
    app = create_app()

    def override_get_db():
        db = TestingSessionLocal()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c


def test_create_and_list(client):
    p1 = {
        "nombre": "PanFrancés",
        "sku": "PAN-0001",
        "categoria": "Pan",
        "precio_unitario": 1.25,
        "stock": 120,
        "disponible": True,
    }
    r = client.post("/api/v1/productos/", json=p1)
    assert r.status_code == 201, r.text
    data = r.json()
    assert data["sku"] == "PAN-0001"

    p2 = {
        "nombre": "Croissant",
        "sku": "PAS-0101",
        "categoria": "Pastelería",
        "precio_unitario": 2.75,
        "stock": 60,
        "disponible": True,
    }
    r2 = client.post("/api/v1/productos/", json=p2)
    assert r2.status_code == 201, r2.text

    r3 = client.get("/api/v1/productos/")
    assert r3.status_code == 200
    items = r3.json()
    assert isinstance(items, list)
    assert len(items) == 2


def test_get_update_delete(client):
    p = {
        "nombre": "PanFrancés",
        "sku": "PAN-0001",
        "categoria": "Pan",
        "precio_unitario": 1.25,
        "stock": 120,
        "disponible": True,
    }
    r = client.post("/api/v1/productos/", json=p)
    assert r.status_code == 201, r.text
    pid = r.json()["id"]

    # GET
    g = client.get(f"/api/v1/productos/{pid}")
    assert g.status_code == 200
    assert g.json()["sku"] == "PAN-0001"

    # UPDATE
    u = client.put(
        f"/api/v1/productos/{pid}",
        json={"precio_unitario": 1.50, "stock": 110},
    )
    assert u.status_code == 200, u.text
    data = u.json()
    assert float(data["precio_unitario"]) == 1.50
    assert data["stock"] == 110

    # DELETE
    d = client.delete(f"/api/v1/productos/{pid}")
    assert d.status_code == 204

    # GET 404
    g2 = client.get(f"/api/v1/productos/{pid}")
    assert g2.status_code == 404


def test_validations(client):
    # precio negativo -> 422
    bad = {
        "nombre": "Malo",
        "sku": "BAD-0001",
        "categoria": "Pan",
        "precio_unitario": -1,
        "stock": 0,
        "disponible": True,
    }
    r = client.post("/api/v1/productos/", json=bad)
    assert r.status_code == 422

    # categoria inválida -> 422
    bad2 = {
        "nombre": "Raro",
        "sku": "RAR-0001",
        "categoria": "Snacks",
        "precio_unitario": 1.0,
        "stock": 1,
        "disponible": True,
    }
    r2 = client.post("/api/v1/productos/", json=bad2)
    assert r2.status_code == 422

    # SKU duplicado -> 400
    ok = {
        "nombre": "PanFrancés",
        "sku": "PAN-0001",
        "categoria": "Pan",
        "precio_unitario": 1.25,
        "stock": 120,
        "disponible": True,
    }
    client.post("/api/v1/productos/", json=ok)
    dup = dict(ok)
    dup["nombre"] = "Otro"
    r3 = client.post("/api/v1/productos/", json=dup)
    assert r3.status_code == 400
