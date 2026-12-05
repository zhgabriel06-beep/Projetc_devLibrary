from contextlib import contextmanager
from datetime import datetime

import pytest
from factory.base import Factory
from factory.declarations import LazyAttribute, Sequence
from fastapi.testclient import TestClient
from sqlalchemy import StaticPool, create_engine, event
from sqlalchemy.orm import Session

from fast_zero.app import app
from fast_zero.database import get_session
from fast_zero.models import User, table_registry
from fast_zero.security import get_password_hash


class UserFactory(Factory):
    class Meta:
        model = User

    username = Sequence(lambda n: f'test{n}')
    email = LazyAttribute(lambda obj: f'{obj.username}@example.com')
    password = Sequence(lambda n: get_password_hash(f'password{n}'))


# Fixture que disponibiliza um cliente de testes para a aplicação.
# Assim, podemos fazer requisições HTTP nos testes sem iniciar o servidor.
@pytest.fixture
def client(session: Session):
    def get_session_override():
        yield session

    app.dependency_overrides[get_session] = get_session_override

    with TestClient(app) as test_client:
        yield test_client

    app.dependency_overrides.clear()


@pytest.fixture
def session():
    engine = create_engine(
        'sqlite:///:memory:',
        connect_args={'check_same_thread': False},
        poolclass=StaticPool,
    )
    table_registry.metadata.create_all(engine)

    with Session(engine) as session:
        yield session

    table_registry.metadata.drop_all(engine)
    engine.dispose()


@contextmanager
def mock_db_time(model=User, time=datetime(2026, 1, 1)):

    def fake_time_hook(mapper, connection, target):

        if hasattr(target, 'created_at'):
            target.created_at = time

    def fake_update_hook(mapper, connection, target):
        if hasattr(target, 'updated_at'):
            target.updated_at = time

    event.listen(model, 'before_insert', fake_time_hook)
    event.listen(model, 'before_update', fake_update_hook)

    try:
        yield time
    finally:
        event.remove(model, 'before_insert', fake_time_hook)
        event.remove(model, 'before_update', fake_update_hook)


@pytest.fixture
def mock_time():
    return mock_db_time


TEST_PASSWORD = 'secret123'


@pytest.fixture
def user(session):
    user = User(
        username='teste',
        email='teste@test.com',
        password=get_password_hash(TEST_PASSWORD),
    )
    session.add(user)
    session.commit()
    session.refresh(user)

    return user


@pytest.fixture
def token(client, user):
    response = client.post(
        '/auth/token/',
        data={'username': user.email, 'password': TEST_PASSWORD},
    )

    return response.json()['access_token']
