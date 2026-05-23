import requests

from data.urls import (BASE_URL, REGISTER_ENDPOINT, LOGIN_ENDPOINT,
                       USER_ENDPOINT, INGREDIENTS_ENDPOINT, ORDERS_ENDPOINT)


def register_user(data):
    return requests.post(BASE_URL + REGISTER_ENDPOINT, json=data)


def login_user(email, password):
    return requests.post(BASE_URL + LOGIN_ENDPOINT, json={
        'email': email,
        'password': password
    })


def delete_user(access_token):
    return requests.delete(BASE_URL + USER_ENDPOINT, headers={
        'Authorization': access_token
    })


def get_ingredients():
    return requests.get(BASE_URL + INGREDIENTS_ENDPOINT)


def create_order_api(ingredients, access_token):
    return requests.post(BASE_URL + ORDERS_ENDPOINT,
                         json={'ingredients': ingredients},
                         headers={'Authorization': access_token})
