import requests

# Send a GET request to the products API
response = requests.get(
    "https://api.practicesoftwaretesting.com/products",
    timeout=10
)

# Print the status code
print("Status code:", response.status_code)

# Convert the response to JSON
data = response.json()

# Print the total number of products
print("Total products:", data["total"])