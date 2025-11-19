import sys
from dotenv import load_dotenv
import os
from kiteconnect import KiteConnect

load_dotenv()

def main():
    if len(sys.argv) < 2:
        print("Usage: python get_price.py <symbol>")
        return
    
    symbol = sys.argv[1]
    
    kc = KiteConnect(api_key=os.getenv("API_KEY"))
    kc.set_access_token(os.getenv("ACCESS_TOKEN"))
    
    try:
        quote = kc.quote(f"NSE:{symbol}")
        price = quote[f"NSE:{symbol}"]["last_price"]
        print(f"📊 {symbol}: ₹{price}")
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()