from dotenv import load_dotenv
import os
from kiteconnect import KiteConnect

load_dotenv()

# Initialize KiteConnect
api_key = os.getenv("API_KEY")
access_token = os.getenv("ACCESS_TOKEN")

if not api_key or not access_token:
    print("Error: API_KEY or ACCESS_TOKEN not found in .env file")
    exit(1)

kc = KiteConnect(api_key=api_key)
kc.set_access_token(access_token)

# Verify token is valid by checking profile
try:
    profile = kc.profile()
    print(f"Authenticated as: {profile['user_name']}")
except Exception as e:
    print(f" Authentication failed: {e}")
    print(" Your access token may be expired. Run 'python get_access_token.py' to generate a new one.")
    exit(1)

def place_order(symbol, qty, action):
    try:
        order_id = kc.place_order(
            variety="regular",
            exchange="NSE",
            tradingsymbol=symbol, 
            transaction_type=action,
            quantity=qty,
            product="CNC",
            order_type="MARKET"
        )
        print(f"Order placed successfully! Order ID: {order_id}")
        return order_id
    except Exception as e:
        print(f" Order placement failed: {e}")
        raise

# Test trades
if __name__ == "__main__":
    place_order("GTLINFRA", 1,"BUY")
