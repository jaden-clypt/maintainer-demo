from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_create_subscription_with_coupon():
    resp = client.post(
        "/v1/subscriptions", json={"plan": "basic", "coupon_code": "WELCOME10"}
    )
    assert resp.status_code == 200
    assert resp.json()["price"] == 9.0
