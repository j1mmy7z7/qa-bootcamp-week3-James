from conftest import db


# No product has negative stock.
def test_no_negative_stock(db):
   cur = db.cursor()
   rows = cur.execute("""
        SELECT * FROM products p WHERE p.stock < 0;
       """).fetchall()

   assert rows == [], 'The should no stock with negative stock'


def test_no_null_stock(db):
    cur = db.cursor()
    rows = cur.execute("""
        SELECT * FROM products WHERE stock IS NULL;
    """).fetchall()

    assert rows == [], "Products should not have NULL stock values"



# Every order item has a quantity of at least 1.

def test_orderItem_has_atleast_one_quantity(db):
    cur = db.cursor()
    rows = cur.execute("""
        SELECT * FROM order_items
        WHERE quantity < 1;
    """).fetchall()

    assert rows == [], "Order item quantities should be at least 1"



def test_orderItem_quantity_not_null(db):
    cur = db.cursor()
    rows = cur.execute("""
        SELECT * FROM order_items
        WHERE quantity IS NULL;
    """).fetchall()

    assert rows == [], "Order item quantities should not be NULL"
