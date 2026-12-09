import os
import requests
import pytest
import uuid
from dotenv import load_dotenv

load_dotenv()

URL = "https://api.practicesoftwaretesting.com"

# admin token for default admin accout
@pytest.fixture(scope="session")
def admin_token():
    data = {
        "email": os.getenv("ADMIN_EMAIL"),
        "password": os.getenv("ADMIN_PASSWORD")
    }

    r = requests.post(
        f'{URL}/users/login',
        json=data,
        timeout=10
    )

    assert r.status_code == 200, "Admin login should succeed"

    token = r.json()['access_token']
    assert token, "Authentication token should not be empty"

    yield token

    logout_r = requests.get(
            f'{URL}/users/logout',
            headers={"Authorization": f"Bearer {token}"},
            timeout=10
        )

    assert logout_r.status_code == 200, "Admin logout should succeed"

def test_category_creation(admin_token):
    unique_id = uuid.uuid4().hex[:8]
    data = {
        "parent_id": "",
        "name": f"category-{unique_id}",
        "slug": f"category-{unique_id}",
        }

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }

    r = requests.post(f'{URL}/categories', headers=headers, json=data, timeout=10)

    assert r.status_code == 201, 'The status cod show created with 201'

    category_data = r.json()
    assert category_data['name'] == data['name'], "the names match"
    assert category_data['slug'] == data['slug'], "the slugs match"

    headers = {
            "Authorization": f"Bearer {admin_token}"
        }

    r = requests.delete(
        f'{URL}/categories/{category_data['id']}',
            headers=headers,
            timeout=10
        )

    assert r.status_code == 204


@pytest.fixture
def category_id():
    r = requests.get(f"{URL}/categories", timeout=10)
    assert r.status_code == 200, "Could not fetch categories"
    categories = r.json()
    assert categories, "No categories available"

    return categories[0]["id"]


@pytest.fixture
def brand_id():
    r = requests.get(f"{URL}/brands", timeout=10)
    assert r.status_code == 200, "Could not fetch brands"

    brands = r.json()
    assert brands, "No brands available"

    return brands[0]["id"]

# tests needs a valid image id, random image id returns 500 from the server
@pytest.fixture
def image_id():
    r = requests.get(f'{URL}/images', timeout=10)
    assert r.status_code == 200, "could not fetch images"

    images = r.json()
    return images[0]['id']



@pytest.mark.parametrize("name, price, location, rentals", [
    ("Test Product One", 25, "1", "0"),
    ("Test Product Two", 35, "1", "0"),
    ("Test Product Three", 45, "1", "0"),
    ("Test Product Four", 55, "1", "0"),
    ("Test product one", 25, "1", "0"),
])

def test_add_product(admin_token, category_id, brand_id, name, price, image_id, location, rentals):
    data = {
        "name": name,
        "description": f"Description for {name}",
        "price": price,
        "category_id": category_id,
        "brand_id": brand_id,
        "product_image_id": image_id,
        "is_location_offer": location,
        "is_rental": rentals
    }

    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }

    r = requests.post(f"{URL}/products", headers=headers, json=data, timeout=10)

    assert r.status_code == 201, f"Failed to create {name}: {r.text}"

    product = r.json()
    assert product["name"] == name
    assert product["price"] == price
    assert product["category"]["id"] == category_id
    assert product["brand"]["id"] == brand_id

    # check if our products are on the page
    r = requests.get(f'{URL}/products/{product['id']}' , timeout=10)

    assert r.status_code == 200, "product should return 200"

    fetched_product = r.json()
    assert fetched_product['id'] == product['id'], "the product ids should match"
    assert fetched_product['name'] == product['name'], "the names should match"
    assert product["category"]["id"] == product['category']['id'], "the category id should match"
    assert product["brand"]["id"] == product['brand']["id"], "the brand ids should match"

    headers = {
            "Authorization": f"Bearer {admin_token}"
        }

    r = requests.delete(
        f'{URL}/products/{product['id']}',
            headers=headers,
            timeout=10
        )

    assert r.status_code == 204
