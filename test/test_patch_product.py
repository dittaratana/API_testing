import requests
import json
from jsonschema import validate, ValidationError
import allure
from dotenv import load_dotenv
import os

load_dotenv()

BASE_URL = os.getenv('BASE_URL')
API_KEY = os.getenv('API_KEY')

@allure.title('Test PATCH Product')
@allure.description('Verify that the PATCH product API successfully update a product.')
@allure.severity(allure.severity_level.CRITICAL)
def test_patch_product(auth_token, product_id):
    with allure.step('1. Prepare request param and body'): 
        endpoint_product = '/rest/v1/products'
        headers_product = {'Apikey':API_KEY, 'Authorization':f'Bearer {auth_token}', 'prefer' : 'return=representation'}
        param_patch = {'id' : f'eq.{(product_id)}'}
        body_update ={'name': 'Laptop Gaming', 'description': 'High performance gaming laptop', 'price': 15000000, 'stock': 10, 'category': 'Electronics'}
    
    with allure.step('2. Send PATCH product request'):
        response_patch = requests.patch(url=f'{BASE_URL}{endpoint_product}', params=param_patch, json=body_update, headers=headers_product)
    
    with allure.step('3. Verify status code and response'):
        assert response_patch.status_code == 200
        file = open('schema/schema_patch_product.json','r')
        schema = json.loads(file.read())
        try:
            validate(instance=response_patch.json(), schema=schema)
        except ValidationError as error:
            assert False, f'Json schema error: {error}'
