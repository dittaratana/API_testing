import requests
from jsonschema import validate, ValidationError
from dotenv import load_dotenv
import os
import pytest

load_dotenv()

BASE_URL = os.getenv('BASE_URL')
API_KEY = os.getenv('API_KEY')

@pytest.fixture(scope="session")
def auth_token():
    endpoint_login = '/auth/v1/token'
    param_login = {'grant_type':'password'}
    body_login = {'email': 'uno.testing3@gmail.com','password': '1234567890'}
    
    response_login = requests.post(url=f'{BASE_URL}{endpoint_login}', params = param_login, json = body_login)
    access_token = response_login.json()['access_token']
    return access_token

@pytest.fixture(scope="session")
def user_id(auth_token):
    endpoint_user = '/auth/v1/user'
    headers={'Apikey':API_KEY, 'Authorization':f'Bearer {auth_token}'}
    response_user = requests.get(url=f'{BASE_URL}{endpoint_user}',headers=headers)

    user_id = response_user.json()['id']  
    return user_id
    
@pytest.fixture
def product_id(auth_token,user_id):
    endpoint_product = '/rest/v1/products'
    body_product = {'name': 'Laptop Gaming', 'description': 'High performance gaming laptop',  'price': 15000000, 'stock': 10, 'category': 'Electronics', 'user_id':user_id}
    headers_product = {'Apikey':API_KEY, 'Authorization':f'Bearer {auth_token}', 'prefer' : 'return=representation'}
    response_product = requests.post(url=f'{BASE_URL}{endpoint_product}',json=body_product,headers=headers_product)

    product_id = response_product.json()[0]['id']
    return product_id