import logging
from src.auth import authenticate_kite
from src.trading import Trader

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

def main():
    print("Starting Zerodha Trading Bot...")
    
    # Authenticate
    kite = authenticate_kite()
    if not kite:
        print("Authentication failed! Check your API credentials.")
        return
    
    print("Successfully authenticated!")
    
    # Initialize trader
    trader = Trader(kite)
    
    # Test: Get profile info
    profile = kite.profile()
    print(f"Logged in as: {profile['user_name']}")
    
    # Test: Get instruments count
    nse_instruments = trader.get_instruments("NSE")
    print(f"Available NSE instruments: {len(nse_instruments)}")

if __name__ == "__main__":
    main()