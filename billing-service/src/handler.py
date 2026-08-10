"""Request handler for the billing service."""

def handle_request(req):
    if not req.get("customer_id"):
        raise ValueError("customer_id is required")
    return {"status": "accepted", "customer_id": req["customer_id"]}
