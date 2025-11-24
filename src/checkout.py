from .core_api_client import create_payment


def checkout(cart):
    payload = create_payment(amount=cart.total_with_discounts(), currency=cart.currency)
    if payload["status"] != "pending":
        raise RuntimeError("Unexpected payment state")

    if cart.requires_invoice():
        payload["invoice_id"] = cart.invoice_id

    return {"status": "ok", "payment": payload}
