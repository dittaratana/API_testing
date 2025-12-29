import requests
import json
from jsonschema import validate, ValidationError
import allure
from dotenv import load_dotenv
import os

load_dotenv()

BASE_URL = os.getenv('BASE_URL')
API_KEY = os.getenv('API_KEY')

@allure.title('Test POST Product')
@allure.description('Verify that the POST product API successfully creates a product.')
@allure.severity(allure.severity_level.CRITICAL)
def test_post_product(auth_token, user_id):
    with allure.step('1. Prepare request headers and body'):    
        endpoint_product = '/rest/v1/products'
        body_product = {'name': 'Laptop Gaming', 'description': 'High performance gaming laptop',  'price': 15000000, 'stock': 10, 'category': 'Electronics', 'user_id':user_id}
        headers_product = {'Apikey':API_KEY, 'Authorization':f'Bearer {auth_token}', 'prefer' : 'return=representation'}
    
    with allure.step('2. Send POST product request'):
        response_product = requests.post(url=f'{BASE_URL}{endpoint_product}',json=body_product,headers=headers_product)

    with allure.step('3. Verify status code and response'):
        assert response_product.status_code == 201
        file = open('schema/schema_post_product.json','r')
        schema = json.loads(file.read())
        try:
            validate(instance=response_product.json(), schema=schema)
        except ValidationError as error:
            assert False, f'Json schema error: {error}'

