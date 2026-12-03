import requests


def test_api():
    URL = "https://api.practicesoftwaretesting.com/products"
    response = requests.get(URL, timeout=10)
    assert (response.status_code) == 200, 'The status code should be 200'

    data = response.json()
    assert (int(data['total'])) > 0, 'The total field should be greater than 0'
    products = data['data']

    assert "name" in products[0], "Each product should have a name field"
    assert "description" in products[0], "Each product should have a description field"
    assert "price" in products[0], "Each product should have a price field"
