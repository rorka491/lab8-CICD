from fastapi import FastAPI, HTTPException

from app.discount import final_price

app = FastAPI(title="Lab 8")


@app.get("/")
def root() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/discount")
def discount(amount: int) -> dict[str, int]:
    try:
        price = final_price(amount)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
    return {"amount": amount, "final_price": price}


@app.get("/test-content-delivery")
def test_content_delivery() -> dict[str, str]:
    return {"status": "content delivery test passed"}