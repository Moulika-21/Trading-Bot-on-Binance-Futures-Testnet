from bot.client import BinanceFuturesClient
from bot.validators import validate_all
from bot.logging_config import setup_logging

logger = setup_logging()

def build_order_params(symbol, side, order_type, quantity, price=None, stop_price=None, time_in_force="GTC"):
    params = {
        "symbol": symbol,
        "side": side,
        "type": "STOP" if order_type == "STOP_LIMIT" else order_type,
        "quantity": str(quantity),
    }
    if order_type == "LIMIT":
        params["price"] = str(price)
        params["timeInForce"] = time_in_force
    elif order_type == "STOP_LIMIT":
        params["price"] = str(price)
        params["stopPrice"] = str(stop_price)
        params["timeInForce"] = time_in_force
    return params

def display_order_summary(symbol, side, order_type, quantity, price, stop_price):
    print("\n" + "=" * 50)
    print("        ORDER REQUEST SUMMARY")
    print("=" * 50)
    print(f"  Symbol     : {symbol}")
    print(f"  Side       : {side}")
    print(f"  Type       : {order_type}")
    print(f"  Quantity   : {quantity}")
    if price:
        print(f"  Price      : {price}")
    if stop_price:
        print(f"  Stop Price : {stop_price}")
    print("=" * 50)

def display_order_response(response):
    print("\n" + "=" * 50)
    print("        ORDER RESPONSE")
    print("=" * 50)
    print(f"  Order ID     : {response.get('orderId', 'N/A')}")
    print(f"  Status       : {response.get('status', 'N/A')}")
    print(f"  Executed Qty : {response.get('executedQty', 'N/A')}")
    print(f"  Avg Price    : {response.get('avgPrice', 'N/A')}")
    print(f"  Type         : {response.get('type', 'N/A')}")
    print(f"  Side         : {response.get('side', 'N/A')}")
    print(f"  Symbol       : {response.get('symbol', 'N/A')}")
    print("=" * 50)

def place_order(symbol, side, order_type, quantity, price=None, stop_price=None, api_key=None, api_secret=None):
    symbol, side, order_type, quantity, price, stop_price = validate_all(
        symbol, side, order_type, quantity, price, stop_price
    )

    display_order_summary(symbol, side, order_type, quantity, price, stop_price)

    client = BinanceFuturesClient(api_key=api_key, api_secret=api_secret)
    params = build_order_params(symbol, side, order_type, quantity, price, stop_price)

    logger.info(f"Placing {order_type} {side} order for {quantity} {symbol}")

    try:
        response = client.place_order(**params)
        display_order_response(response)
        logger.info(f"Order placed successfully: orderId={response.get('orderId')}")
        print("\n✅ Order placed successfully!")
        return response
    except RuntimeError as e:
        logger.error(f"Order failed: {e}")
        print(f"\n❌ Order failed: {e}")
        raise
