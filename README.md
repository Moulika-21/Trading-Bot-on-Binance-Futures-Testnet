# Binance Futures Testnet Trading Bot

A modular Python trading bot for placing orders on Binance Futures Testnet (USDT-M).

## Setup

```bash
pip install -r requirements.txt
export BINANCE_API_KEY="your_testnet_api_key"
export BINANCE_API_SECRET="your_testnet_api_secret"
```

## Usage

### CLI Mode
```bash
python cli.py order --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
python cli.py order --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.1 --price 2000
python cli.py order --symbol BTCUSDT --side BUY --type STOP_LIMIT --quantity 0.001 --price 70000 --stop-price 69500
```

### Interactive Mode
```bash
python cli.py interactive
```

## Project Structure
```
trading_bot/
  bot/
    __init__.py          # Package init
    client.py            # Binance REST API wrapper with HMAC signing
    orders.py            # Order execution and display logic
    validators.py        # Input validation
    logging_config.py    # Logging setup (file + console)
  cli.py                 # CLI entry point (argparse)
  requirements.txt
  README.md
```

## Features
- MARKET, LIMIT, and STOP_LIMIT orders
- BUY and SELL support
- Input validation
- Structured logging to `app.log`
- Error handling for API, network, and input errors
- Interactive CLI mode
