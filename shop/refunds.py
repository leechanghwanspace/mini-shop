def refund(order, account):
    if order.status != "paid":
        raise ValueError(f"order {order.order_id} is {order.status}")
    order.status = "refunded"
    return order.total
