import re

VALID_SIDES = ("BUY", "SELL")
VALID_ORDER_TYPES = ("MARKET", "LIMIT", "STOP_LIMIT")

def validate_symbol(symbol: str) -> str:
    symbol = symbol.strip().upper()
    if not re.match(r"^[A-Z]{2,10}USDT$", symbol):
        raise ValueError(f"Invalid symbol '{symbol}'. Expected format like BTCUSDT, ETHUSDT.")
    return symbol

def validate_side(side: str) -> str:
    side = side.strip().upper()
    if side not in VALID_SIDES:
        raise ValueError(f"Invalid side '{side}'. Must be BUY or SELL.")
    return side

def validate_order_type(order_type: str) -> str:
    order_type = order_type.strip().upper()
    if order_type not in VALID_ORDER_TYPES:
        raise ValueError(f"Invalid order type '{order_type}'. Must be one of {VALID_ORDER_TYPES}.")
    return order_type

def validate_quantity(quantity: float) -> float:
    if quantity <= 0:
        raise ValueError(f"Quantity must be positive, got {quantity}.")
    return quantity

def validate_price(price: float, order_type: str) -> float:
    if order_type in ("LIMIT", "STOP_LIMIT") and (price is None or price <= 0):
        raise ValueError(f"Price must be positive for {order_type} orders, got {price}.")
    return price

def validate_stop_price(stop_price: float, order_type: str) -> float:
    if order_type == "STOP_LIMIT" and (stop_price is None or stop_price <= 0):
        raise ValueError(f"Stop price must be positive for STOP_LIMIT orders, got {stop_price}.")
    return stop_price

def validate_all(symbol, side, order_type, quantity, price=None, stop_price=None):
    symbol = validate_symbol(symbol)
    side = validate_side(side)
    order_type = validate_order_type(order_type)
    quantity = validate_quantity(quantity)
    if order_type in ("LIMIT", "STOP_LIMIT"):
        price = validate_price(price, order_type)
    if order_type == "STOP_LIMIT":
        stop_price = validate_stop_price(stop_price, order_type)
    return symbol, side, order_type, quantity, price, stop_price
