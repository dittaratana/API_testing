import requests
import json
from jsonschema import validate, ValidationError
import allure
from dotenv import load_dotenv
import os

load_dotenv()

BASE_URL = os.getenv('BASE_URL')
API_KEY = os.getenv('API_KEY')

@allure.title('Test GET User')
@allure.description('Verify that the Get User API returns valid user data successfully')
@allure.severity(allure.severity_level.CRITICAL)

def test_get_user(auth_token):
    with allure.step('1. Prepare request headers'):
        endpoint_user = '/auth/v1/user'
        headers={'Apikey':API_KEY, 'Authorization':f'Bearer {auth_token}'}

    with allure.step('2. Send GET User request'):
        response_user = requests.get(url=f'{BASE_URL}{endpoint_user}',headers=headers)
    
    with allure.step('3. Verify status code and response'):
        assert response_user.status_code == 200
        full_name = response_user.json()['identities'][0]['identity_data']['full_name']
        assert full_name == 'uno'
        global user_id 
        user_id = response_user.json()['id']

        file = open('schema/schema_get_user.json','r')
        schema = json.loads(file.read())
        try:
            validate(instance=response_user.json(), schema=schema)
        except ValidationError as error:
            assert False, f'Json schema error: {error}'