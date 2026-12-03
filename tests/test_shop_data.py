
import pytest


# Rule 1: Every order must belong to an existing customer
@pytest.mark.xfail(
    reason="Known database issue: orders reference nonexistent customers",
    strict=True,
    raises=AssertionError
)
def test_orders_have_valid_customers(db):
    cursor = db.execute("""
        SELECT o.id, o.customer_id
        FROM orders o
        LEFT JOIN customers c ON o.customer_id = c.id
        WHERE c.id IS NULL
    """)

    violations = cursor.fetchall()

    assert len(violations) == 0, (
        f"Orders with invalid customers: {violations}"
    )


# Rule 2: No two customers should share an email address
@pytest.mark.xfail(
    reason="Known database issue: duplicate customer email addresses",
    strict=True,
    raises=AssertionError
)
def test_no_duplicate_customer_emails(db):
    cursor = db.execute("""
        SELECT email, COUNT(*) AS customer_count
        FROM customers
        WHERE email IS NOT NULL
        GROUP BY email
        HAVING COUNT(*) > 1
    """)

    violations = cursor.fetchall()

    assert len(violations) == 0, (
        f"Duplicate customer emails: {violations}"
    )
