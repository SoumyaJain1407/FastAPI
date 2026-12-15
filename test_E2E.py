from fastapi.testclient import TestClient
from main_E2E import app

client = TestClient(app)

def test_eligibility_pass():
    

    response = client.post('/loan-eligibility', json={
        
            'income': 60000,
            'age': 30,
            'employment_status': 'employed'
            
    })

    assert response.status_code == 200
    assert response.json() == {'eligible': True}


def test_eligibility_fail():
    

    response = client.post('/loan-eligibility', json={
        
            'income': 30000,
            'age': 18,
            'employment_status': 'unemployed'
            
    })

    assert response.status_code == 200
    assert response.json() == {'eligible': False}
