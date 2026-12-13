import os

import pytest
from main import create_app
from sqlalchemy import create_engine
from DB.database import Base, get_db
from sqlalchemy.orm import sessionmaker

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
os.environ["JWT_SECRET"] = "test-only-secret-not-for-deployment-123456789"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()


@pytest.fixture()
def test_db():
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def app():
    app = create_app(engine)
    app.dependency_overrides[get_db] = override_get_db
    return app
