import requests
import json
from jsonschema import validate, ValidationError
import allure
from dotenv import load_dotenv
import os

load_dotenv()

BASE_URL = 'https://api-test.kelasotomesyen.com'
API_KEY = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6Im50dWZ4ZnFvbWhta3Vnc3F0eWdtIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NjM2MjU2MTIsImV4cCI6MjA3OTIwMTYxMn0.rK59L5TG51fQmPeAkXT_yOzGWWyUcJbK4jgw-nCIC9Q'

@allure.title('Test Login')
@allure.description('Verify that the login API returns a successful response.')
@allure.severity(allure.severity_level.CRITICAL)
def test_post_login():
    global access_token

    with allure.step('1. Prepare request headers and body'):
        endpoint_login = '/auth/v1/token'
        param_login = {'grant_type':'password'}
        body_login = {'email': 'uno.testing3@gmail.com','password': '1234567890'}
    
    with allure.step('2. Send login POST request'):
        response_login = requests.post(url=f'{BASE_URL}{endpoint_login}', params = param_login, json = body_login)

    
    with allure.step('3. Verify status code and response'):
        assert response_login.status_code == 200
        access_token = response_login.json()['access_token']
        user_email = response_login.json()['user']['email']
        assert user_email == 'uno.testing3@gmail.com'




