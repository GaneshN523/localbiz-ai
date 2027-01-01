
from uuid import uuid4


def test_user_business_product_flow(client):

    # 1. Create user

    unique_email = f"{uuid4().hex}@example.com"

    user_response = client.post(
        "/api/v1/users/",
        json={
            "name": "Ganesh",
            "email": unique_email,
            "password": "StrongPassword123!",
        },
    )

    assert user_response.status_code == 201

    user = user_response.json()

    assert user["name"] == "Ganesh"
    assert "password_hash" not in user

    user_id = user["id"]


    # 2. Create business

    business_response = client.post(
        "/api/v1/businesses/",
        json={
            "owner_id": user_id,
            "name": "ABC Restaurant",
            "city": "Sangli",
            "category": "Restaurant",
            "description": "Local restaurant",
        },
    )

    assert business_response.status_code == 201

    business = business_response.json()

    assert business["owner_id"] == user_id

    business_id = business["id"]


    # 3. Create product

    product_response = client.post(
        "/api/v1/products/",
        json={
            "business_id": business_id,
            "name": "Veg Thali",
            "price": "120.00",
            "description": "Special vegetarian meal",
        },
    )

    assert product_response.status_code == 201

    product = product_response.json()

    assert product["name"] == "Veg Thali"
    assert float(product["price"]) == 120.00

    product_id = product["id"]


    # 4. Retrieve product

    response = client.get(
        f"/api/v1/products/{product_id}"
    )

    assert response.status_code == 200


    # 5. Update product

    response = client.patch(
        f"/api/v1/products/{product_id}",
        json={
            "price": "150.00",
        },
    )

    assert response.status_code == 200
    assert float(response.json()["price"]) == 150.00


    # 6. Delete product

    response = client.delete(
        f"/api/v1/products/{product_id}"
    )

    assert response.status_code == 200


    # 7. Verify deletion

    response = client.get(
        f"/api/v1/products/{product_id}"
    )

    assert response.status_code == 404
