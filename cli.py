#!/usr/bin/env python3
"""
Binance Futures Testnet Trading Bot CLI
"""
import argparse
import sys
from bot.orders import place_order
from bot.logging_config import setup_logging

logger = setup_logging()

def interactive_mode():
    print("\n" + "=" * 50)
    print("  🤖 Binance Futures Testnet Trading Bot")
    print("     Interactive Mode")
    print("=" * 50)

    try:
        symbol = input("\n📊 Enter trading pair (e.g. BTCUSDT): ").strip()
        
        print("\n📈 Select side:")
        print("  1) BUY")
        print("  2) SELL")
        side_choice = input("  Choice [1/2]: ").strip()
        side = "BUY" if side_choice == "1" else "SELL"

        print("\n📋 Select order type:")
        print("  1) MARKET")
        print("  2) LIMIT")
        print("  3) STOP_LIMIT")
        type_choice = input("  Choice [1/2/3]: ").strip()
        type_map = {"1": "MARKET", "2": "LIMIT", "3": "STOP_LIMIT"}
        order_type = type_map.get(type_choice, "MARKET")

        quantity = float(input("\n💰 Enter quantity: ").strip())

        price = None
        stop_price = None
        if order_type in ("LIMIT", "STOP_LIMIT"):
            price = float(input("💲 Enter price: ").strip())
        if order_type == "STOP_LIMIT":
            stop_price = float(input("🛑 Enter stop price: ").strip())

        place_order(symbol, side, order_type, quantity, price, stop_price)

    except KeyboardInterrupt:
        print("\n\n👋 Cancelled.")
    except ValueError as e:
        print(f"\n❌ Invalid input: {e}")
    except Exception as e:
        print(f"\n❌ Error: {e}")

def cli_order(args):
    try:
        place_order(
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price,
            stop_price=args.stop_price,
        )
    except Exception as e:
        logger.error(f"CLI order failed: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(
        description="🤖 Binance Futures Testnet Trading Bot",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python cli.py order --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
  python cli.py order --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.1 --price 2000
  python cli.py order --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.001 --price 70000 --stop-price 69500
  python cli.py interactive
        """
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Order subcommand
    order_parser = subparsers.add_parser("order", help="Place an order via CLI arguments")
    order_parser.add_argument("--symbol", required=True, help="Trading pair (e.g. BTCUSDT)")
    order_parser.add_argument("--side", required=True, choices=["BUY", "SELL"], help="Order side")
    order_parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT", "STOP_LIMIT"], help="Order type")
    order_parser.add_argument("--quantity", required=True, type=float, help="Order quantity")
    order_parser.add_argument("--price", type=float, default=None, help="Limit price")
    order_parser.add_argument("--stop-price", type=float, default=None, dest="stop_price", help="Stop price (STOP_LIMIT)")

    # Interactive subcommand
    subparsers.add_parser("interactive", help="Interactive order placement")

    args = parser.parse_args()

    if args.command == "order":
        cli_order(args)
    elif args.command == "interactive":
        interactive_mode()
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
