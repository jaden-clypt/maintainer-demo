from fastapi import APIRouter
from pydantic import BaseModel

from app.billing.repository import insert_subscription

router = APIRouter()

PLANS = {"basic": 10.0, "pro": 30.0}
COUPONS = {"WELCOME10": 0.10}


class SubscriptionRequest(BaseModel):
    plan: str
    coupon_code: str | None = None


@router.post("/v1/subscriptions")
def create_subscription(req: SubscriptionRequest):
    price = PLANS[req.plan]
    discount = COUPONS[req.coupon_code] * price
    return insert_subscription(req.plan, price - discount, req.coupon_code)
