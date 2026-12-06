from conftest import db, sql_query
import pytest


# Every order belongs to a customer that exists.
@pytest.mark.xfail(strict=True,
        reason="known issue of customer ids of no-existant customer, this will return rows with order with customer whos id do not exists")
def test_order_belongs_to_customer(db, sql_query):
    rows = db.execute(sql_query("customer-exists.sql")).fetchall()
    assert rows == [], 'The rows should be 0 since orders should be linked to exsiting customers'

# No two customers share an email address.
@pytest.mark.xfail(strict=True,
        reason="Known issue of non-unique emails, this will return 2 rows showing the emails")
def test_unique_emails_in_database(db, sql_query):
    rows = db.execute(sql_query("unique-email.sql")).fetchall()
    assert rows == [], 'The rows should be empty since all emails should be nil'

# No product has negative stock.
def test_no_negative_stock(db, sql_query):
    rows = db.execute(sql_query("negative-stock.sql")).fetchall()
    assert rows == [], 'The should no stock with negative stock'


# Every order item has a quantity of at least 1.
@pytest.mark.xfail(strict=True,
    reason="Known issue of orderitems having negative items, some items have zero while others are negative")
def test_orderItem_has_atleast_one_quantity(db, sql_query):
    rows = db.execute(sql_query("quantity-above-one-orderItem.sql")).fetchall()
    assert rows == [], 'quantity in ordertimes should be one or over'


# Every order has at least one item.
@pytest.mark.xfail(strict=True,
    reason="Known issue of orders with no order_items, some orders have no items at all")
def test_atleast_one_item_inOrder(db, sql_query):
    rows = db.execute(sql_query("atleast-one-item-inOrder.sql")).fetchall()
    assert rows == [], 'every order should have at least one order item'
