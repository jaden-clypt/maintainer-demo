from fastapi import FastAPI

from app.billing.subscriptions import router

app = FastAPI(title="maintainer-demo")
app.include_router(router)
