import requests

URL = "https://api.practicesoftwaretesting.com/products"
r = requests.get(URL, timeout=10)
print(f'the status code = {r.status_code}')
data = r.json()
print(f'the total is = {data['total']}')
