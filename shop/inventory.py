import threading


class OutOfStock(Exception):
    pass


class Inventory:
    def __init__(self, stock):
        self._stock_by_id = dict(stock)
        self._lock = threading.Lock()

    def _stock(self, product_id):
        return self._stock_by_id[product_id]

    def _set_stock(self, product_id, value):
        self._stock_by_id[product_id] = value

    def available(self, product_id):
        return self._stock(product_id)

    def reserve(self, product_id, qty):
        if qty <= 0:
            raise ValueError("qty must be positive")
        stock = self._stock(product_id)
        if stock < qty:
            raise OutOfStock(product_id)
        self._set_stock(product_id, stock - qty)

    def release(self, product_id, qty):
        if qty <= 0:
            raise ValueError("qty must be positive")
        self._lock.acquire()
        self._set_stock(product_id, self._stock(product_id) + qty)
        self._lock.release()
