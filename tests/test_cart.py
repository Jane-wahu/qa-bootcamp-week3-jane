import requests

BASE_URL = "https://api.practicesoftwaretesting.com"

HEADERS = {
    "Accept": "application/json"
}


# Get and verify an existing product ID
def get_product_id():
    response = requests.get(
        f"{BASE_URL}/products",
        headers=HEADERS,
        timeout=10
    )

    assert response.status_code == 200

    products = response.json()["data"]
    assert len(products) > 0

    product_id = products[0]["id"]

    # Verify that the product exists
    product_response = requests.get(
        f"{BASE_URL}/products/{product_id}",
        headers=HEADERS,
        timeout=10
    )

    print("Product ID:", product_id)
    print("Product verification status:", product_response.status_code)

    assert product_response.status_code == 200
    assert product_response.json()["id"] == product_id

    return product_id


# TC01: Add a product to the cart
def test_add_product_to_cart(cart):
    product_id = get_product_id()

    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        headers=HEADERS,
        json={
            "product_id": product_id,
            "quantity": 1
        },
        timeout=10
    )

    assert response.status_code == 200


# TC02: Add a product without quantity
def test_missing_quantity(cart):
    product_id = get_product_id()

    # Confirm the cart exists before adding a product
    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        headers=HEADERS,
        timeout=10
    )

    print("Cart ID:", cart)
    print("Cart status before request:", cart_response.status_code)

    assert cart_response.status_code == 200

    # Send a request without quantity
    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        headers=HEADERS,
        json={
            "product_id": product_id
        },
        timeout=10
    )

    print("Accept header:", response.request.headers.get("Accept"))
    print("Status code:", response.status_code)
    print("Response body:", response.text)

    assert response.status_code == 422