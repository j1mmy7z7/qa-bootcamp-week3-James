from conftest import db
import pytest


# Every order belongs to a customer that exists.
@pytest.mark.xfail(strict=True,
        reason="known issue of customer ids of no-existant customer, this will return rows with order with customer whos id do not exists")
def test_order_belongs_to_customer(db):
    cur = db.cursor()
    rows =  cur.execute("""
        SELECT o.*
        FROM orders o
        LEFT JOIN customers c
        ON o.customer_id  = c.id
        WHERE c.id IS NULL;
        """
    ).fetchall()
    assert rows == [], 'The rows should be 0 since orders should be linked to exsiting customers'

# No two customers share an email address.
@pytest.mark.xfail(strict=True,
    reason="Known issue of non-unique emails, this will return 2 rows showing the emails")
def test_unique_emails_in_database(db):
    cur = db.cursor()
    rows = cur.execute("""
        SELECT c.email  , COUNT(*) FROM customers c
        WHERE c.email IS NOT NUll
        GROUP BY c.email  HAVING COUNT (*) > 1;
        """).fetchall()

    assert rows == [], 'The rows should be empty since all emails should be nil'

# No product has negative stock.
def test_no_negative_stock(db):
   cur = db.cursor()
   rows = cur.execute("""
        SELECT * FROM products p WHERE p.stock < 0;
       """).fetchall()

   assert rows == [], 'The should no stock with negative stock'


# Every order item has a quantity of at least 1.
@pytest.mark.xfail(strict=True,
    reason="Known issue of orderitems having negative items, some items have zero while others are negative")
def test_orderItem_has_atleast_one_quantity(db):
    cur = db.cursor()
    rows = cur.execute("""
        SELECT * FROM order_items oi
        WHERE oi.quantity < 1;
        """).fetchall()

    assert rows == [], 'quantity in ordertimes should be one or over'


# Every order has at least one item.
@pytest.mark.xfail(strict=True,
    reason="Known issue of order having items that are null, orders are attached to order items whos quantities are null")
def test_atleast_one_item_inOrder(db):
    cur = db.cursor()
    rows = cur.execute("""
        -- Every order has at least one item
        SELECT
	o.*,
	oi.quantity
        FROM
	orders o
        LEFT JOIN order_items oi
        ON o.id = oi.order_id
        WHERE
	oi.quantity IS NULL;

        """).fetchall()

    assert rows == [], 'every orders linked order item should be 1 and above'
