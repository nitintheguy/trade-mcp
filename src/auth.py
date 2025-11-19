import logging
from kiteconnect import KiteConnect
from config.settings import Config

logging.basicConfig(level=logging.DEBUG)

def authenticate_kite():
    kite = KiteConnect(api_key=Config.API_KEY)
    
    try:
        data = kite.generate_session(Config.REQUEST_TOKEN, api_secret=Config.API_SECRET)
        kite.set_access_token(data["access_token"])
        logging.info("Successfully authenticated with Zerodha")
        return kite
    except Exception as e:
        logging.error(f"Authentication failed: {e}")
        return None

def get_login_url():
    kite = KiteConnect(api_key=Config.API_KEY)
    return kite.login_url()