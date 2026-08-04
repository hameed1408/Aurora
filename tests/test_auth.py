import pytest
from app import create_app
from database.db import db
from database.models import User

@pytest.fixture
def client():
    app = create_app('testing')
    with app.test_client() as test_client:
        with app.app_context():
            db.create_all()
            yield test_client
            db.session.remove()
            db.drop_all()

def test_register_and_login(client):
    # Test Register
    res = client.post('/api/auth/register', json={
        'username': 'testuser',
        'email': 'test@example.com',
        'password': 'password123'
    })
    assert res.status_code == 200
    json_data = res.get_json()
    assert json_data['success'] is True
    assert json_data['data']['username'] == 'testuser'

    # Test Login
    res_login = client.post('/api/auth/login', json={
        'email': 'test@example.com',
        'password': 'password123'
    })
    assert res_login.status_code == 200
    assert res_login.get_json()['success'] is True
