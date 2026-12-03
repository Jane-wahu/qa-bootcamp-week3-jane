
import pytest
import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


# Get an available product ID
def get_product_id():
    response = requests.get(
        f"{BASE_URL}/products",
        timeout=10
    )

    assert response.status_code == 200

    products = response.json()["data"]

    available_products = [
        product for product in products
        if product.get("in_stock") is True
    ]

    assert available_products, "No available products found"

    return available_products[0]["id"]


# Add a product to the cart
def add_product_to_cart(cart, product_id):
    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": product_id,
            "quantity": 1
        },
        timeout=10
    )

    assert response.status_code == 200


# Retrieve cart items
def get_cart_items(cart):
    response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10
    )

    assert response.status_code == 200

    return response.json()["cart_items"]


# Test 1: Update product quantity using different values
@pytest.mark.parametrize("new_quantity", [2, 3])
def test_update_cart_quantity(cart, new_quantity):
    product_id = get_product_id()

    add_product_to_cart(cart, product_id)

    items = get_cart_items(cart)

    assert any(
        item["product_id"] == product_id
        and item["quantity"] == 1
        for item in items
    )

    response = requests.put(
        f"{BASE_URL}/carts/{cart}/product/quantity",
        json={
            "product_id": product_id,
            "quantity": new_quantity
        },
        timeout=10
    )

    assert response.status_code == 200

    # Verify that the quantity was actually updated
    items = get_cart_items(cart)

    assert any(
        item["product_id"] == product_id
        and item["quantity"] == new_quantity
        for item in items
    ), f"Product quantity was not updated to {new_quantity}"


# Test 2: Remove a product from the cart
def test_remove_product_from_cart(cart):
    product_id = get_product_id()

    add_product_to_cart(cart, product_id)

    items = get_cart_items(cart)

    assert any(
        item["product_id"] == product_id
        for item in items
    )

    response = requests.delete(
        f"{BASE_URL}/carts/{cart}/product/{product_id}",
        timeout=10
    )

    assert response.status_code == 204

    # Verify that the product was actually removed
    items = get_cart_items(cart)

    assert not any(
        item["product_id"] == product_id
        for item in items
    ), "Product was not removed from the cart"



# Specific exception for the known response mismatch
class KnownResponseMismatch(AssertionError):
    pass


# Test 3: Check the documented quantity update response
@pytest.mark.xfail(
    reason="Known API mismatch: documented success field is missing",
    strict=True,
    raises=KnownResponseMismatch
)
def test_update_quantity_response_contract(cart):
    product_id = get_product_id()

    add_product_to_cart(cart, product_id)

    response = requests.put(
        f"{BASE_URL}/carts/{cart}/product/quantity",
        json={
            "product_id": product_id,
            "quantity": 2
        },
        timeout=10
    )

    assert response.status_code == 200

    body = response.json()

    print("Expected response:", {"success": True})
    print("Actual response:", body)

    if body == {"result": "item added or updated"}:
        raise KnownResponseMismatch(
            f"Documented success field is missing: {body}"
        )

    assert body.get("success") is True, (
        f"Expected success to be True, received: {body}"
    )
