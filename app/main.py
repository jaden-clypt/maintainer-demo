import os

from fastapi import FastAPI

from app.billing.subscriptions import router

if os.environ.get("SENTRY_DSN"):
    import sentry_sdk

    sentry_sdk.init(
        dsn=os.environ["SENTRY_DSN"],
        release=os.environ.get("SENTRY_RELEASE", "a81d02f"),
        environment="production",
        traces_sample_rate=0,
        send_default_pii=False,
    )

app = FastAPI(title="maintainer-demo")
app.include_router(router)
