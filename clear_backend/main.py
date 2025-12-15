from fastapi import FastAPI
from .database import engine, Base
from .routers import product, cart, order, user, contact, seller

app = FastAPI(title="Farm-Pick Clear Backend")

Base.metadata.create_all(bind=engine)

app.include_router(product.router)
app.include_router(cart.router)
app.include_router(order.router)
app.include_router(user.router)
app.include_router(contact.router)
app.include_router(seller.router)


@app.get("/")
def root():
    return {"message": "Farm-Pick clear backend — update DATABASE_URL in clear_backend/database.py"}
