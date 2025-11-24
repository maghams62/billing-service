from .core_api_client import create_payment


def checkout(cart):
    payload = create_payment(amount=cart.total, currency=cart.currency)
    if payload["status"] != "pending":
        raise RuntimeError("Unexpected payment state")
    return {"status": "ok", "payment": payload}
