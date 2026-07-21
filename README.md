# Simple Trading Bot - Binance Futures Testnet

This is a simple trading bot that places **MARKET** and **LIMIT** orders on the Binance Futures Testnet.

The entire implementation is contained in a **single file** (`simple_bot.py`) to keep the code easy to read and understand.

## What's Included (5 Simple Steps)

1. **Logging Setup** - Every order is recorded in the `trading_bot.log` file.
2. **get_client()** - Connects to the Binance Futures Testnet. The `python-binance` library automatically handles API authentication and request signing.
3. **check_input()** - Validates the user's input before sending any request. If the input is invalid, the process stops immediately.
4. **place_order()** - Sends the order to Binance and displays the response.
5. **main()** - Accepts user input through the command-line interface (CLI).

## Setup

1. Create a Binance Futures Testnet account:
   https://testnet.binancefuture.com

   * Sign in using GitHub, then generate your API Key and API Secret.

2. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## How to Run

**Market Order:**

```bash
python simple_bot.py --api_key YOUR_KEY --api_secret YOUR_SECRET \
  --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

**Limit Order:**

```bash
python simple_bot.py --api_key YOUR_KEY --api_secret YOUR_SECRET \
  --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 65000
```

After running the bot, the terminal will display:

* The order request summary
* The order result (`orderId`, `status`, `executedQty`, `avgPrice`)
* Success ✅ or Failed ❌

The complete order details will also be saved in the `trading_bot.log` file.

## What Happens with Invalid Input

The bot validates all inputs **before** sending any request to Binance.

| Invalid Input                      | Message                                       |
| ---------------------------------- | --------------------------------------------- |
| Quantity is 0 or negative          | "Quantity must be greater than 0."            |
| Price is missing for a LIMIT order | "A valid price is required for LIMIT orders." |
| Side is not BUY or SELL            | "Side must be either BUY or SELL."            |
| Order type is not MARKET or LIMIT  | "Order type must be either MARKET or LIMIT."  |

If the API key is invalid or there is a network issue, the bot catches the exception and displays a clear error message instead of crashing.

## Assumptions

* The `timeInForce` for all LIMIT orders is set to `GTC` (Good-Til-Cancelled).
* Only **MARKET** and **LIMIT** orders are supported, as required for the assignment.
* The `python-binance` library is used because it automatically handles API authentication and request signing, making the implementation simple and concise.
