import requests
import json
from jsonschema import validate, ValidationError
import allure
from dotenv import load_dotenv
import os

load_dotenv()

BASE_URL = os.getenv('BASE_URL')
API_KEY = os.getenv('API_KEY')

@allure.title('Test DELETE Product')
@allure.description('Verify that the DELETE product API successfully delete a product.')
@allure.severity(allure.severity_level.CRITICAL)
def test_delete_product(product_id):
    with allure.step('1. Prepare request param and body'): 
        endpoint_product = '/rest/v1/products'
        param_patch = {'id' : f'eq.{(product_id)}'}
    
    with allure.step('2. Send DELETE product request'):
        response_delete = requests.delete(url=f'{BASE_URL}{endpoint_product}', params=param_patch)
    
    with allure.step('3. Verify status code'):
        assert response_delete.status_code == 204
