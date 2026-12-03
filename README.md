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

You should see `1 passed`. Because `pytest.ini` puts `src` on the path, your tests can import the code directly:

```python
from chatbot import ask, all_answers
from agent import run_agent
```

## Run python-basics file

- to run the exmaple files run (ensure you env in on) 
```bash
pyhon3 python_basics/{filename}.py
```

to test the profile_validator we run 
```bash
pyhon3 src/profile_validator.py
```

## tests
to run test in the tests files you can run
```bash
pytest -v tests/{filenname}.py
```

or just run
```bash
pytest -v
```


## experiments
We also run some experiment test which creates eval functions
to run it we run
```bash
pytest -v experimetns/test_chatbot_rules.py
```

 
