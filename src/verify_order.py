import requests

ORDER_API_BASE = "https://api.anycompany.example.com"


def verify_order_before_refund(order_id: str) -> bool:
    """환불 처리 전 주문이 배송 완료 상태인지 주문 서비스에 확인한다."""
    resp = requests.get(f"{ORDER_API_BASE}/orders/{order_id}")
    resp.raise_for_status()
    data = resp.json()
    return data["orderStatus"] == "DELIVERED"
