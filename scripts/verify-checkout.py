import json
from urllib.request import Request, urlopen

payload = {"items": [{"product_id": "apples", "quantity": 500}]}

request = Request(
    "http://127.0.0.1:8000/checkout",
    data=json.dumps(payload).encode(),
    headers={"Content-Type": "application/json"},
    method="POST",
)

with urlopen(request, timeout=5) as response:
    receipt = json.load(response)

assert receipt["subtotal_cents"] == 100
assert receipt["discount_cents"] == 20
assert receipt["total_cents"] == 80

print("Test E2E réussi : remise de 20 %, total de 80 centimes.")
