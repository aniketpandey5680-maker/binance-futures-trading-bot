"""
SIMPLE TRADING BOT - Binance Futures Testnet
=============================================
Ye pura bot ek hi file mein hai, taaki logic samajhna easy ho.

Kya karta hai:
1. Binance Futures Testnet se connect karta hai
2. MARKET ya LIMIT order place karta hai
3. Order ka result (success/fail) print karta hai
4. Har order ka record "trading_bot.log" file mein save karta hai

Kaise chalayein:
    python simple_bot.py --api_key YOUR_KEY --api_secret YOUR_SECRET \
        --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01

    python simple_bot.py --api_key YOUR_KEY --api_secret YOUR_SECRET \
        --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 65000
"""

import argparse
import logging

from binance.client import Client
from binance.enums import ORDER_TYPE_MARKET, ORDER_TYPE_LIMIT, TIME_IN_FORCE_GTC


# --------------------------------------------------------------------
# STEP 1: Logging setup
# Har order ki detail is file mein save hogi (success ho ya fail)
# --------------------------------------------------------------------
logging.basicConfig(
    filename="trading_bot.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
)


# --------------------------------------------------------------------
# STEP 2: Binance Testnet client banate hain
# python-binance library khud signature/security handle kar leti hai,
# isliye humein manually kuch nahi karna padta
# --------------------------------------------------------------------
def get_client(api_key, api_secret):
    client = Client(api_key, api_secret, testnet=True)
    return client


# --------------------------------------------------------------------
# STEP 3: Input check karne ka simple function
# Agar user galat input de (jaise negative quantity), to yaha pakda jayega
# --------------------------------------------------------------------
def check_input(symbol, side, order_type, quantity, price):
    if not symbol:
        raise ValueError("Symbol dena zaroori hai (jaise BTCUSDT)")

    if side not in ("BUY", "SELL"):
        raise ValueError("Side sirf BUY ya SELL ho sakta hai")

    if order_type not in ("MARKET", "LIMIT"):
        raise ValueError("Order type sirf MARKET ya LIMIT ho sakta hai")

    if quantity <= 0:
        raise ValueError("Quantity 0 se zyada honi chahiye")

    if order_type == "LIMIT" and (price is None or price <= 0):
        raise ValueError("LIMIT order ke liye sahi price dena zaroori hai")


# --------------------------------------------------------------------
# STEP 4: Order place karne ka function (yahi bot ka main kaam hai)
# --------------------------------------------------------------------
def place_order(client, symbol, side, order_type, quantity, price=None):
    # Pehle input check karo, galat hua to yahi rok denge
    check_input(symbol, side, order_type, quantity, price)

    # Order bhejne se pehle uska summary dikhao
    print("\n--- Order Request ---")
    print(f"Symbol   : {symbol}")
    print(f"Side     : {side}")
    print(f"Type     : {order_type}")
    print(f"Quantity : {quantity}")
    if order_type == "LIMIT":
        print(f"Price    : {price}")

    try:
        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=ORDER_TYPE_MARKET,
                quantity=quantity,
            )
        else:  # LIMIT
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=ORDER_TYPE_LIMIT,
                quantity=quantity,
                price=price,
                timeInForce=TIME_IN_FORCE_GTC,  # order tab tak active rahega jab tak cancel na ho
            )

        # Success hua -> log file mein save karo aur user ko dikhao
        logging.info("ORDER SUCCESS | %s", order)

        print("\n--- Order Response ---")
        print(f"Order ID     : {order.get('orderId')}")
        print(f"Status       : {order.get('status')}")
        print(f"Executed Qty : {order.get('executedQty')}")
        print(f"Avg Price    : {order.get('avgPrice')}")
        print("\nResult: ✅ SUCCESS")
        return order

    except Exception as error:
        # Kuch bhi galat ho (API error, internet issue, wrong keys) - yaha pakda jayega
        logging.error("ORDER FAILED | %s", error)
        print(f"\nResult: ❌ FAILED - {error}")
        return None


# --------------------------------------------------------------------
# STEP 5: CLI - yaha se user terminal mein command chalayega
# --------------------------------------------------------------------
def main():
    parser = argparse.ArgumentParser(description="Simple Binance Futures Testnet Trading Bot")
    parser.add_argument("--api_key", required=True, help="Aapki testnet API key")
    parser.add_argument("--api_secret", required=True, help="Aapki testnet API secret")
    parser.add_argument("--symbol", required=True, help="Jaise BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY ya SELL")
    parser.add_argument("--type", required=True, dest="order_type", help="MARKET ya LIMIT")
    parser.add_argument("--quantity", required=True, type=float, help="Kitni quantity trade karni hai")
    parser.add_argument("--price", type=float, default=None, help="LIMIT order ke liye price")

    args = parser.parse_args()

    # User ne chahe chota ya bada letter likha ho, hum usko upper-case mein badal denge
    symbol = args.symbol.upper()
    side = args.side.upper()
    order_type = args.order_type.upper()

    try:
        # Pehle input check karo - ye internet ke bina hi ho jayega,
        # isliye galat input turant pakda jayega, connection banane se pehle
        check_input(symbol, side, order_type, args.quantity, args.price)

        # Ab hi Binance se connect karo
        client = get_client(args.api_key, args.api_secret)
        place_order(client, symbol, side, order_type, args.quantity, args.price)
    except ValueError as e:
        # Ye tab aayega jab check_input() mein kuch galat mila
        print(f"\nInput Error: {e}")
    except Exception as e:
        # Ye tab aayega jab connection ya API keys mein hi problem ho
        logging.error("STARTUP/NETWORK ERROR | %s", e)
        print(f"\nSomething went wrong: {e}")


if __name__ == "__main__":
    main()
