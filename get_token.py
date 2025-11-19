from dotenv import load_dotenv
import os
from kiteconnect import KiteConnect

load_dotenv()

# Get API key from .env
api_key = os.getenv("API_KEY")

if not api_key:
    print("❌ API Key not found in .env file")
else:
    kite = KiteConnect(api_key=api_key)
    login_url = kite.login_url()
    
    print("=" * 70)
    print("🔗 STEP 1: Visit this URL in your browser:")
    print("=" * 70)
    print(login_url)
    print("=" * 70)
    print("\n📝 STEP 2: After login, you'll be redirected")
    print("📝 STEP 3: Copy the 'request_token' from the URL")
    print("📝 STEP 4: Update your .env file with the real request_token")
    print("\nExample URL after login:")
    print("http://localhost:8000/?request_token=AbC123XyZ456&action=login")
    print("                                 ↑↑↑↑↑↑↑↑↑↑↑↑")
    print("                          Copy this part only!")
    print("=" * 70)