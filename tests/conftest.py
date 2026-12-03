import requests
import pytest
import sqlite3
from pathlib import Path
from test_setup import DB_PATH

URL = "https://api.practicesoftwaretesting.com"

print(DB_PATH)

@pytest.fixture
def cart():
    r = requests.post(f'{URL}/carts', timeout=10)
    assert r.status_code == 201, "Cart should be created"
    cart_id = (r.json())['id']
    # print(f'This cart_id before yelding -- {cart_id}')
    yield cart_id
    del_request = requests.delete(f'{URL}/carts/{cart_id}', timeout=10)
    assert (del_request.status_code) == 204, "Assert the cart is deleted, returns 204"

    # r = requests.get(f'{URL}/carts/{cart_id}', timeout=10)
    # print(f'The response code for cleanup cart is {r.status_code}')


@pytest.fixture
def product_id():
    r = requests.get(f'{URL}/products', timeout=10)

    # assert the homepage is working
    assert (r.status_code) == 200, "Homepage returns status code of 200"
    products = r.json()

    # check for products on the page
    assert len(products['data']) > 0, "Check their is atleast one product on the page"

    # get the first product
    product = products['data'][0]
    assert "id" in product, "checks if the product has an id field"

    return product['id']


def test_add_product(cart, product_id):
    data = { 'product_id': product_id, 'quantity': 7}
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }

    cart_r = requests.post(f'{URL}/carts/{cart}', headers=headers, json=data, timeout=10)
    assert cart_r.status_code == 200, "Enter a product to the cart should respond with 200"

    r = requests.get(f'{URL}/carts/{cart}', timeout=10)
    assert r.status_code == 200, "The response is 200 and the cart is present"

    cart_data = r.json()
    assert len(cart_data['cart_items']) == 1, "Cart should contain one item"
    assert cart_data['cart_items'][0]['product_id'] == product_id, "Product id should match"
    assert cart_data['cart_items'][0]['quantity'] == 7, "quantity should be match"

def test_add_product_with_no_quantity(cart, product_id):
    data = { 'product_id': product_id}
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }

    cart_r = requests.post(f'{URL}/carts/{cart}', headers=headers, json=data, timeout=10)
    assert cart_r.status_code == 422, "Enter a product without quantity , should return 422"
    assert "quantity" in cart_r.json()["errors"], "Expected validation error for the quantity field"


# database fixture
@pytest.fixture
def db():
    connection = sqlite3.connect(DB_PATH)
    yield connection
    connection.close()
