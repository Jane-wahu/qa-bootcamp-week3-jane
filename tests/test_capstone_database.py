# Test 1: Check that products do not have negative stock
def test_no_negative_product_stock(db):
    total = db.execute(
        "SELECT COUNT(*) FROM products"
    ).fetchone()[0]

    assert total > 0, "Products table is empty"

    cursor = db.execute("""
        SELECT id, name, stock
        FROM products
        WHERE stock < 0
    """)

    violations = cursor.fetchall()

    assert len(violations) == 0, (
        f"Products with negative stock: {violations}"
    )


# Test 2: Check that every order item has a valid order
def test_order_items_have_valid_orders(db):
    total = db.execute(
        "SELECT COUNT(*) FROM order_items"
    ).fetchone()[0]

    assert total > 0, "Order items table is empty"

    cursor = db.execute("""
        SELECT oi.id, oi.order_id, oi.product_id
        FROM order_items oi
        LEFT JOIN orders o ON oi.order_id = o.id
        WHERE o.id IS NULL
    """)

    violations = cursor.fetchall()

    assert len(violations) == 0, (
        f"Order items with missing orders: {violations}"
    )