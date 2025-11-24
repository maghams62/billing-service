import json
import urllib.request


CORE_API_URL = "https://core-api.internal/v1/payments/create"


def create_payment(*, amount: float, currency: str) -> dict:
    request = urllib.request.Request(
        CORE_API_URL,
        method="POST",
        data=json.dumps({"amount": amount, "currency": currency}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=5) as handle:
        return json.loads(handle.read())
