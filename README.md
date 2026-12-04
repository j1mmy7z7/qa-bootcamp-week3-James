# QA Bootcamp: Week 3 starter

This is your starting point for Week 3. Create your own copy with **Use this template**, then clone your copy.

## What's in here

| Folder | What it's for |
|---|---|
| `data/` | `shop.db`, a SQLite database for an online hardware shop (customers, products, orders, order_items). |
| `sql/` | `customer-exists.sql`, `negative-stock.sql`, `unique-email.sql`, `atleast-one-item-inorder.sql`, `quantity-above-one-orderItem.sql` |
| `python_basics/` | Your Python practice scripts go here. |
| `src/` | Code you will test: `chatbot/` (a returns-policy chatbot) and `agent/` (a customer-support agent). Treat both as black boxes: test them through their functions and don't read their code. Also we have `profile_validator` for python version of profile_validator |
| `tests/` | Your pytest tests. `test_setup.py` checks your environment is ready. |

## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Mac or Linux:

```bash
source venv/bin/activate
```

Windows:

```
venv\Scripts\activate
```

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
pytest
```

Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```

## Run python-basics file

- to run the example files run (ensure your env is on)
```bash
python3 python_basics/{filename}.py
```

to test the profile_validator we run
```bash
python3 src/profile_validator.py
```

## tests

Each file in `tests/` covers a different area:

| File | What it covers |
|---|---|
| `conftest.py` | Shared fixtures: `cart`, `product_id`, `db`; also holds two cart API tests (add product, missing quantity) |
| `main.py` | Helpers (`get_weather`, `add`, `divide`, `is_prime`), not tests themselves |
| `test_setup.py` | Environment/Python version and `shop.db` readiness |
| `test_api.py` | Public products API smoke test (status, total, fields) |
| `test_capstone_api.py` | Admin login/logout, category create/delete, product create/fetch/delete (parametrized) |
| `test_capstone_db.py` | Stock and order-item integrity checks, incl. xfail known issues |
| `test_shop_data.py` | DB integrity: order→customer, unique emails, negative stock, quantity, order items, with `xfail(strict=True)` markers |
| `test_profile_validator.py` | `is_notified` cases + parametrized table |
| `test_pytests_basics.py` | Unit tests for helpers in `main.py` |
| `test_agent.py` | Agent tool selection, args, order status, step limits (parametrized) |

With `@pytest.mark.xfail(strict=True)`, a marked test that unexpectedly **starts passing** is reported as a failure (`XPASS(strict)`), which is useful for a known defect because it flags that the bug is fixed and the stale marker should be removed.

To run all tests:

```bash
pytest -v
```

To run one file or one test:

```bash
pytest -v tests/test_shop_data.py
pytest -v tests/test_shop_data.py::test_unique_emails_in_database
```

To show expected-failure / strict-pass details:

```bash
pytest -v -rx
```


## experiments
We also run some experiment tests which create eval functions.
to run it we run
```bash
pytest -v experiments/test_chatbot_rules.py
```
