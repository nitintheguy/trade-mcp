from dotenv import load_dotenv
import os
from kiteconnect import KiteConnect
from urllib.parse import urlparse, parse_qs
import webbrowser

load_dotenv()

api_key = os.getenv("API_KEY")
kite = KiteConnect(api_key=api_key)

print("🔄 COMPLETE AUTHENTICATION FLOW")
print("=" * 50)

# Step 1: Get login URL
login_url = kite.login_url()
print("\n1. 🔗 Visit this URL in your browser:")
print("=" * 40)
print(login_url)
print("=" * 40)

# Try to open browser automatically
try:
    webbrowser.open(login_url)
    print("🌐 Browser opened automatically!")
except:
    print("⚠️  Could not open browser automatically. Please copy the URL above.")

# Step 2: Get new request token
print("\n2. 📝 After login, paste the FULL redirect URL or just the request token:")
print("   (Example: http://localhost:8000/?request_token=ABC123&action=login)")
print("   (Or just: ABC123)")
user_input = input("\nEnter URL or token: ").strip()

# Extract token from URL if it's a full URL
if user_input.startswith('http'):
    try:
        parsed = urlparse(user_input)
        params = parse_qs(parsed.query)
        if 'request_token' in params:
            new_request_token = params['request_token'][0]
            print(f"✅ Extracted token: {new_request_token}")
        else:
            print("❌ No request_token found in URL")
            exit(1)
    except Exception as e:
        print(f"❌ Error parsing URL: {e}")
        exit(1)
else:
    new_request_token = user_input

try:
    # Step 3: Generate access token
    print("\n3. 🔑 Generating access token...")
    data = kite.generate_session(new_request_token, api_secret=os.getenv("API_SECRET"))
    access_token = data["access_token"]
    
    # Step 4: Save to .env
    with open('.env', 'w') as f:
        f.write(f"API_KEY={api_key}\n")
        f.write(f"API_SECRET={os.getenv('API_SECRET')}\n")
        f.write(f"REQUEST_TOKEN={new_request_token}\n")
        f.write(f"ACCESS_TOKEN={access_token}\n")
    
    print("\n✅ SUCCESS! Tokens updated in .env")
    print(f"📅 Access token valid until market close")
    
    # Test it
    kite.set_access_token(access_token)
    profile = kite.profile()
    print(f"👤 Logged in as: {profile['user_name']}")
    
except Exception as e:
    print(f"❌ Error: {e}")