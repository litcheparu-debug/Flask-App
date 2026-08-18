import json
from app import app
 
def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200
    assert b"Hello, CI/CD!" in response.data

def test_add_two_positive_numbers():
    """Test adding two positive integers"""
    client = app.test_client()
    response = client.get('/add?a=7&b=6')
    data = json.loads(response.data)
    
    assert response.status_code == 200
    assert data['result'] == 13