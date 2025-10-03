import requests
import json

BASE_URL = "http://127.0.0.1:8000/"
HEADERS = {
    "ContentType": "application/json"
}

def create_book(base_url: str, headers: dict) -> json:
    endpoint = base_url + "book/create"
    payload = {
        "title": "The Hobbit",
        "author": "J.R.R. Tolkien"
    }
    get_response = requests.post(url=endpoint, json=payload)
    return get_response.json()


def register_user(base_url: str, headers: dict) -> json:
    endpoint = base_url + "account/register"
    payload = {
        "username": "Alice",
        "email": "alice@email.com",
        "password": "mypassword"
    }
    get_response = requests.post(url=endpoint, json=payload, headers=headers)
    return get_response.json()


def list_book(base_url: str, headers: dict) -> json:
    endpoint = base_url + "book/get"
    get_response = requests.get(url=endpoint)
    return get_response.json()

def borrow_book(base_url: str, headers: dict) -> json:
    endpoint = base_url + "book/borrow/1"
    payload = {
        "user": "1",
    }
    get_response = requests.post(url=endpoint, json=payload, headers=headers)
    return get_response.json()

print(
    create_book(base_url=BASE_URL, headers=HEADERS)
)
