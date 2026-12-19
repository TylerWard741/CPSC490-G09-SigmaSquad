import pytest


@pytest.fixture
def vehicle_id(client):
    response = client.post(
        "/users/1/vehicles",
        json={"trim_id": 1}
    )
    assert response.status_code == 201
    return response.get_json()["vehicle"]["id"]


@pytest.mark.parametrize("mileage, expected", [
    (4499, "When Convenient"),
    (4500, "Due Soon"),
    (5000, "Due Now"),
    (5001, "Overdue"),
])
def test_empty_history(client, vehicle_id, mileage, expected):
    response = client.patch(
        f"/vehicles/{vehicle_id}",
        json={"current_mileage": mileage}
    )
    assert response.status_code == 200

    response = client.get(
        f"/vehicles/{vehicle_id}/service-records"
    )
    assert response.status_code == 200

    body = response.get_json()
    assert body["service_records"] == []

    assert {
        key: value["label"]
        for key, value in body["recommendations"].items()
    } == {
        "Oil change": "When Convenient",
        "Tire rotation": expected,
        "Brake inspection": expected,
    }


def test_partial_history(client, vehicle_id):
    types = client.get(
        "/service-types"
    ).get_json()["service_types"]

    oil = next(
        item["id"] for item in types
        if item["name"] == "Oil change"
    )

    url = f"/vehicles/{vehicle_id}/service-records"

    response = client.post(url, json={
        "service_type_id": oil,
        "service_date": "2026-10-15",
        "mileage": 10000
    })

    assert response.status_code == 201

    body = client.get(url).get_json()

    assert body["recommendations"]["Oil change"]["window_start"] == 20000
    assert body["recommendations"]["Tire rotation"]["label"] == "Overdue"
    assert body["recommendations"]["Brake inspection"]["label"] == "Overdue"


def test_missing_mileage(client, vehicle_id):
    body = client.get(
        f"/vehicles/{vehicle_id}/service-records"
    ).get_json()

    assert len(body["recommendations"]) == 3

    assert all(
        item["label"] is None
        for item in body["recommendations"].values()
    )