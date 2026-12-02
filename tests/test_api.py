import requests

BASE_URL = "https://api.practicesoftwaretesting.com"


# Check that the products API works
def test_get_products():
    response = requests.get(
        f"{BASE_URL}/products",
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()

    assert type(data["total"]) is int
    assert data["total"] > 0


# Check the first product's name and price
def test_product_details():
    response = requests.get(
        f"{BASE_URL}/products",
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data["data"]) > 0

    product = data["data"][0]

    assert isinstance(product["name"], str)
    assert product["name"].strip() != ""
    assert isinstance(product["price"], (int, float))
    assert product["price"] > 0