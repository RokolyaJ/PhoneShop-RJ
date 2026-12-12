import requests

BASE_URL = "http://localhost:5000"


def test_home():
    response = requests.get(f"{BASE_URL}/")
    assert response.status_code == 200


def test_get_phones():
    response = requests.get(f"{BASE_URL}/phones")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_add_phone():
    phone = {
        "brand": "Samsung",
        "model": "Galaxy S24",
        "price": 350000,
        "stock": 8
    }

    response = requests.post(
        f"{BASE_URL}/phones",
        json=phone
    )

    assert response.status_code == 201


def test_inventory_value():
    response = requests.get(
        f"{BASE_URL}/analytics/inventory-value"
    )

    assert response.status_code == 200
    assert "inventory_value" in response.json()


def test_low_stock():
    response = requests.get(
        f"{BASE_URL}/analytics/low-stock"
    )

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_delete_phone():

    phone = {
        "brand": "Apple",
        "model": "iPhone 17",
        "price": 500000,
        "stock": 2
    }

    create_response = requests.post(
        f"{BASE_URL}/phones",
        json=phone
    )

    phone_id = create_response.json()["id"]

    delete_response = requests.delete(
        f"{BASE_URL}/phones/{phone_id}"
    )

    assert delete_response.status_code == 200
