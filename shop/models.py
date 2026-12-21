from dataclasses import dataclass
from datetime import date


@dataclass(frozen=True)
class CartItem:
    product_id: int
    name: str
    price: int  # 원 단위 정수
    qty: int


@dataclass(frozen=True)
class Coupon:
    code: str
    rate: float  # 0.1 = 10% 할인
    expires: date


@dataclass
class Account:
    user_id: int
    points: int = 0


@dataclass
class Order:
    order_id: int
    total: int
    points_earned: int
    status: str = "paid"
