from http import HTTPStatus

from fastapi.testclient import TestClient


def test_create_user(client: TestClient):
    user_data = {
        'username': 'johndoe',
        'email': 'john.doe@example.com',
        'password': 'secret123',
    }
    response = client.post('/users/', json=user_data)

    assert response.status_code == HTTPStatus.CREATED
    data = response.json()
    assert data['username'] == 'johndoe'
    assert 'id' in data


def test_get_user(client: TestClient, user):
    response = client.get(f'/users/{user.id}')

    assert response.status_code == HTTPStatus.OK
    assert response.json() == {
        'id': user.id,
        'username': user.username,
    }


def test_get_user_not_found(client: TestClient):
    response = client.get('/users/999')

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'User not found'}


def test_create_user_conflict(client: TestClient, user):
    user_data = {
        'username': 'johndoe',
        'email': user.email,  # Using the same email as the existing user
        'password': 'secret123',
    }
    response = client.post('/users/', json=user_data)
    assert response.status_code == HTTPStatus.CONFLICT
    assert response.json() == {'detail': 'User already exists'}


def test_delete_user(client, user, token):
    response = client.delete(
        f'/users/{user.id}',
        headers={'Authorization': f'Bearer {token}'},
    )

    assert response.status_code == HTTPStatus.OK

    # Verify that the user is deleted
    response = client.get(f'/users/{user.id}')
    assert response.status_code == HTTPStatus.NOT_FOUND


def test_delete_user_not_found(client: TestClient, token):
    headers = {'Authorization': f'Bearer {token}'}
    response = client.delete('/users/999', headers=headers)

    assert response.status_code == HTTPStatus.NOT_FOUND
    assert response.json() == {'detail': 'User not found'}


def test_delete_user_unauthorized(client: TestClient):
    response = client.delete('/users/1')  # No token provided

    assert response.status_code == HTTPStatus.UNAUTHORIZED
    assert response.json() == {'detail': 'Not authenticated'}


def test_delete_user_forbidden(client: TestClient, user, token):
    # Create another user to test forbidden access
    another_user_data = {
        'username': 'janedoe',
        'email': 'jane.doe@example.com',
        'password': 'secret123',
    }
    response = client.post('/users/', json=another_user_data)
    assert response.status_code == HTTPStatus.CREATED

    # Try to delete the other user with the original user's token
    response = client.delete(
        f'/users/{response.json()["id"]}',
        headers={'Authorization': f'Bearer {token}'},
    )

    assert response.status_code == HTTPStatus.FORBIDDEN
    assert response.json() == {
        'detail': 'You are not authorized to delete this user'
    }


def test_get_all_users(client: TestClient, user):
    response = client.get('/users/')

    assert response.status_code == HTTPStatus.OK
    data = response.json()
    assert isinstance(data, list)
    assert any(u['id'] == user.id for u in data)
