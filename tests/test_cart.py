
import pytest
import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


# Get an existing product ID
def get_product_id():
    response = requests.get(
        f"{BASE_URL}/products",
        timeout=10
    )

    assert response.status_code == 200

    return response.json()["data"][0]["id"]


# TC01: Add a product to the cart
def test_add_product_to_cart(cart):
    product_id = get_product_id()

    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": product_id,
            "quantity": 1
        },
        timeout=10
    )

    assert response.status_code == 200


# TC02: Add a product without quantity
@pytest.mark.xfail(
    reason="Missing quantity returns 404 instead of 422",
    strict=True,
    raises=AssertionError
)
def test_missing_quantity(cart):
    product_id = get_product_id()

    # Confirm the cart exists before adding a product
    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10
    )

    print("Cart ID:", cart)
    print("Cart status before request:", cart_response.status_code)

    assert cart_response.status_code == 200

    # Send a request without quantity
    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": product_id
        },
        timeout=10
    )

    print("Status code:", response.status_code)
    print("Response body:", response.text)

    assert response.status_code == 422
