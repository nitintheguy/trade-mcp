import sys
from dotenv import load_dotenv
import os
from kiteconnect import KiteConnect
import json

load_dotenv()

def place_order(symbol, qty, action):
    """Place an order and return JSON result"""
    try:
    
        api_key = os.getenv("API_KEY")
        access_token = os.getenv("ACCESS_TOKEN")
        
        if not api_key or not access_token:
            result = {
                "success": False,
                "error": "API_KEY or ACCESS_TOKEN not found in .env file"
            }
            print(json.dumps(result))
            sys.exit(1)
        
        kc = KiteConnect(api_key=api_key)
        kc.set_access_token(access_token)
        
        # Verify token is valid
        try:
            profile = kc.profile()
        except Exception as e:
            result = {
                "success": False,
                "error": f"Authentication failed: {str(e)}"
            }
            print(json.dumps(result))
            sys.exit(1)
        
        # Place order
        order_id = kc.place_order(
            variety="regular",
            exchange="NSE",
            tradingsymbol=symbol.upper(), 
            transaction_type=action.upper(),
            quantity=int(qty),
            product="CNC",
            order_type="MARKET"
        )
        
        result = {
            "success": True,
            "order_id": str(order_id),
            "symbol": symbol.upper(),
            "quantity": int(qty),
            "action": action.upper(),
            "user": profile['user_name']
        }
        print(json.dumps(result))
        return order_id
        
    except Exception as e:
        result = {
            "success": False,
            "error": str(e)
        }
        print(json.dumps(result))
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) != 4:
        result = {
            "success": False,
            "error": "Usage: python place_order.py <symbol> <quantity> <action>"
        }
        print(json.dumps(result))
        sys.exit(1)
    
    symbol = sys.argv[1]
    quantity = sys.argv[2]
    action = sys.argv[3]
    
    place_order(symbol, quantity, action)

