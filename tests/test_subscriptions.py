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


def test_create_subscription_with_null_coupon():
    resp = client.post(
        "/v1/subscriptions", json={"plan": "basic", "coupon_code": None}
    )
    assert resp.status_code == 200
    assert resp.json()["price"] == 10.0


def test_price_is_never_negative():
    for plan in ("basic", "pro"):
        for coupon in (None, "WELCOME10"):
            resp = client.post(
                "/v1/subscriptions", json={"plan": plan, "coupon_code": coupon}
            )
            assert resp.status_code == 200
            assert resp.json()["price"] >= 0
