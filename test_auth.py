from dotenv import load_dotenv
import os
from kiteconnect import KiteConnect
import logging

logging.basicConfig(level=logging.INFO)
load_dotenv()

def test_auth():
    api_key = os.getenv("API_KEY")
    api_secret = os.getenv("API_SECRET") 
    request_token = os.getenv("REQUEST_TOKEN")
    
    print("🔍 Checking credentials...")
    print(f"API Key: {api_key}")
    print(f"API Secret: {'Set' if api_secret else 'Not set'}")
    print(f"Request Token: {request_token}")
    
    try:
        kite = KiteConnect(api_key=api_key)
        print("✅ KiteConnect initialized")
        
        data = kite.generate_session(request_token, api_secret=api_secret)
        kite.set_access_token(data["access_token"])
        print("✅ Authentication successful!")
        
        profile = kite.profile()
        print(f"✅ Logged in as: {profile['user_name']}")
        print(f"✅ User ID: {profile['user_id']}")
        print(f"✅ Email: {profile['email']}")
        
        # Get margins
        margins = kite.margins()
        print(f"✅ Available cash: {margins['equity']['available']['cash']}")
        
        return kite
        
    except Exception as e:
        print(f"❌ Authentication failed: {e}")
        return None

if __name__ == "__main__":
    test_auth()