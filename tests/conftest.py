import requests
import pytest
import sqlite3
from pathlib import Path
from test_setup import DB_PATH

URL = "https://api.practicesoftwaretesting.com"
SQL_DIR = Path(__file__).resolve().parent.parent / "sql"

print(DB_PATH)


@pytest.fixture
def sql_query():
    def load(name):
        return (SQL_DIR / name).read_text(encoding="utf-8")

    return load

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


# database fixture
@pytest.fixture
def db():
    connection = sqlite3.connect(DB_PATH)
    yield connection
    connection.close()
