import requests
from conftest import URL, cart, product_id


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
