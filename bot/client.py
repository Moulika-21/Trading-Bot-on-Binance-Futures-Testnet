import hashlib
import hmac
import time
import requests
import os
from urllib.parse import urlencode
from bot.logging_config import setup_logging

logger = setup_logging()

BASE_URL = "https://testnet.binancefuture.com"

class BinanceFuturesClient:
    def __init__(self, api_key=None, api_secret=None):
        self.api_key = api_key or os.environ.get("BINANCE_API_KEY", "")
        self.api_secret = api_secret or os.environ.get("BINANCE_API_SECRET", "")
        self.base_url = BASE_URL
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key,
            "Content-Type": "application/x-www-form-urlencoded",
        })

    def _sign(self, params: dict) -> dict:
        params["timestamp"] = int(time.time() * 1000)
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        params["signature"] = signature
        return params

    def _request(self, method, endpoint, params=None, signed=True):
        url = f"{self.base_url}{endpoint}"
        params = params or {}
        if signed:
            params = self._sign(params)

        logger.debug(f"API Request: {method} {url}")
        logger.debug(f"Params: {params}")

        try:
            if method == "GET":
                resp = self.session.get(url, params=params, timeout=10)
            else:
                resp = self.session.post(url, data=params, timeout=10)

            logger.debug(f"Response status: {resp.status_code}")
            logger.debug(f"Response body: {resp.text}")

            resp.raise_for_status()
            return resp.json()

        except requests.exceptions.HTTPError as e:
            error_data = {}
            try:
                error_data = resp.json()
            except Exception:
                pass
            logger.error(f"HTTP Error: {e} | Response: {error_data}")
            raise RuntimeError(f"API Error ({resp.status_code}): {error_data.get('msg', str(e))}")

        except requests.exceptions.ConnectionError as e:
            logger.error(f"Connection Error: {e}")
            raise RuntimeError(f"Network error: Could not connect to Binance. {e}")

        except requests.exceptions.Timeout as e:
            logger.error(f"Timeout Error: {e}")
            raise RuntimeError(f"Request timed out: {e}")

    def get_server_time(self):
        return self._request("GET", "/fapi/v1/time", signed=False)

    def get_ticker_price(self, symbol: str):
        return self._request("GET", "/fapi/v1/ticker/price", {"symbol": symbol}, signed=False)

    def place_order(self, **kwargs):
        return self._request("POST", "/fapi/v1/order", kwargs)

    def get_account_info(self):
        return self._request("GET", "/fapi/v2/account")
