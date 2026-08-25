from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_subscription_with_coupon():
    resp = client.post(
        "/v1/subscriptions", json={"plan": "basic", "coupon_code": "WELCOME10"}
    )
    assert resp.status_code == 200
    assert resp.json()["price"] == 9.0


def test_create_subscription_without_coupon():
    resp = client.post("/v1/subscriptions", json={"plan": "basic"})
    assert resp.status_code == 200
    body = resp.json()
    assert body["price"] == 10.0
    assert body["coupon_code"] is None


def test_create_subscription_with_unknown_coupon():
    resp = client.post(
        "/v1/subscriptions", json={"plan": "basic", "coupon_code": "NOPE"}
    )
    assert resp.status_code == 200
    assert resp.json()["price"] == 10.0
