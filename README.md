# Simple Trading Bot - Binance Futures Testnet

Ye ek simple bot hai jo Binance Futures Testnet pe MARKET aur LIMIT order
place karta hai. Pura code **ek hi file** (`simple_bot.py`) mein hai, taaki
padh ke samajhna easy ho.

## Isme kya hai (5 simple steps)

1. **Logging setup** - har order ka record `trading_bot.log` file mein save hota hai
2. **get_client()** - Binance Testnet se connect karta hai (`python-binance`
   library khud API signature/security handle karti hai)
3. **check_input()** - user ka diya hua input check karta hai (galat hua to
   yahi rok deta hai, order bhejta hi nahi)
4. **place_order()** - order Binance ko bhejta hai aur result print karta hai
5. **main()** - terminal se input leta hai (CLI)

## Setup

1. Binance Futures Testnet pe account banao: https://testnet.binancefuture.com
   - GitHub se login karo, phir API Key + Secret generate karo

2. Library install karo:
   ```bash
   pip install -r requirements.txt
   ```

## Kaise Chalayein

**Market order:**
```bash
python simple_bot.py --api_key YOUR_KEY --api_secret YOUR_SECRET \
  --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

**Limit order:**
```bash
python simple_bot.py --api_key YOUR_KEY --api_secret YOUR_SECRET \
  --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.01 --price 65000
```

Chalane ke baad terminal pe dikhega:
- Order kya bhej rahe ho (request summary)
- Order ka result (orderId, status, executedQty, avgPrice)
- Success ✅ ya Failed ❌

Aur `trading_bot.log` file mein full detail save ho jayegi.

## Galat Input Dene Par Kya Hoga

Bot internet pe request bhejne se **pehle** hi input check kar leta hai:

| Galti | Message |
|---|---|
| Quantity 0 ya negative | "Quantity 0 se zyada honi chahiye" |
| LIMIT order me price nahi diya | "LIMIT order ke liye sahi price dena zaroori hai" |
| Side BUY/SELL ke alawa kuch aur | "Side sirf BUY ya SELL ho sakta hai" |
| Type MARKET/LIMIT ke alawa kuch aur | "Order type sirf MARKET ya LIMIT ho sakta hai" |

Agar API key galat ho ya internet na ho, to wo error bhi catch hoke clean
message ke saath print hota hai - code crash nahi karta.

## Assumptions

- LIMIT order ka `timeInForce` hamesha `GTC` (Good-Til-Cancelled) rakha hai
- Sirf MARKET aur LIMIT order support hai (jo task ki core requirement thi)
- `python-binance` library use ki hai kyunki wo signature/security khud
  handle kar leti hai - isse code chota aur simple rehta hai
