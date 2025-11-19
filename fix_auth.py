"""
Quick fix script to regenerate access token
"""
from dotenv import load_dotenv
import os
from kiteconnect import KiteConnect

load_dotenv()

api_key = os.getenv("API_KEY")
api_secret = os.getenv("API_SECRET")
request_token = os.getenv("REQUEST_TOKEN")

print("🔧 FIXING AUTHENTICATION...")
print("="*60)

if not api_key or not api_secret:
    print("❌ API_KEY or API_SECRET missing in .env")
    exit(1)

# Try to use existing request token first
if request_token:
    print("🔄 Trying to regenerate access token from existing REQUEST_TOKEN...")
    try:
        kite = KiteConnect(api_key=api_key)
        data = kite.generate_session(request_token, api_secret=api_secret)
        access_token = data["access_token"]
        
        # Save to .env
        with open('.env', 'w') as f:
            f.write(f"API_KEY={api_key}\n")
            f.write(f"API_SECRET={api_secret}\n")
            f.write(f"REQUEST_TOKEN={request_token}\n")
            f.write(f"ACCESS_TOKEN={access_token}\n")
        
        # Test it
        kite.set_access_token(access_token)
        profile = kite.profile()
        
        print("✅ SUCCESS! Access token regenerated and saved!")
        print(f"👤 Logged in as: {profile['user_name']}")
        print("="*60)
        exit(0)
    except Exception as e:
        print(f"❌ Failed: {e}")
        print("\n💡 REQUEST_TOKEN is expired. You need a new one.")
        print("="*60)

# If we get here, we need a new request token
print("\n📋 You need to get a new REQUEST_TOKEN:")
print("   1. Run: python fresh_auth.py")
print("   2. Or run: python auto_auth.py (for automated flow)")
print("="*60)

