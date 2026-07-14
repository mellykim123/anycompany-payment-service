# AnyCompany Payment Service

AnyCompany 이커머스의 결제 서비스입니다. 환불 처리 전 주문 서비스(anycompany-order-service)의
주문 조회 API를 호출해 주문 상태를 검증합니다.

## 의존성

- `GET /orders/{orderId}` (anycompany-order-service) — 응답의 `orderStatus` 필드로
  주문이 `DELIVERED` 상태인지 확인 후 환불을 진행합니다.
