from dotenv import load_dotenv
import os
import sys
from pathlib import Path
from kiteconnect import KiteConnect

# Fix encoding for Windows console
if sys.platform == 'win32':
    sys.stdout.reconfigure(encoding='utf-8')

# Get the directory where this script is located
script_dir = Path(__file__).parent.absolute()
env_path = script_dir / '.env'

# Load .env file from script directory
load_dotenv(dotenv_path=env_path)

# Your credentials
api_key = os.getenv("API_KEY")
api_secret = os.getenv("API_SECRET") 
request_token = os.getenv("REQUEST_TOKEN")

# Validate required credentials
if not api_key:
    print("❌ Error: API_KEY not found in .env file")
    print("Please add your API_KEY to the .env file")
    sys.exit(1)

if not api_secret:
    print("❌ Error: API_SECRET not found in .env file")
    print("Please add your API_SECRET to the .env file")
    sys.exit(1)

if not request_token:
    print("❌ Error: REQUEST_TOKEN not found in .env file")
    print("\nTo get a new REQUEST_TOKEN:")
    print("1. Run 'python get_token.py' to get the login URL")
    print("2. Or run 'python auto_auth.py' for automated authentication")
    sys.exit(1)

print("Generating Access Token...")
print(f"API Key: {api_key}")
# Show only first 20 chars for security (or full token if shorter)
token_display = request_token[:20] + "..." if len(request_token) > 20 else request_token
print(f"Request Token: {token_display}")

try:
    # Initialize KiteConnect
    kite = KiteConnect(api_key=api_key)
    
    # Generate session and get access token
    data = kite.generate_session(request_token, api_secret=api_secret)
    access_token = data["access_token"]
    
    print("\n✅ SUCCESS! Here's your access token:")
    print("=" * 60)
    print(access_token)
    print("=" * 60)
    
    # Save it to .env file (preserve existing content)
    env_lines = []
    
    # Read existing .env file if it exists
    if env_path.exists():
        with open(env_path, 'r', encoding='utf-8') as f:
            env_lines = f.readlines()
    
    # Update or add ACCESS_TOKEN
    access_token_updated = False
    updated_lines = []
    for line in env_lines:
        if line.strip().startswith('ACCESS_TOKEN='):
            updated_lines.append(f"ACCESS_TOKEN={access_token}\n")
            access_token_updated = True
        else:
            updated_lines.append(line)
    
    # Add ACCESS_TOKEN if it wasn't in the file
    if not access_token_updated:
        updated_lines.append(f"ACCESS_TOKEN={access_token}\n")
    
    # Write back to .env file
    with open(env_path, 'w', encoding='utf-8') as f:
        f.writelines(updated_lines)
    
    print("\n✅ Access token saved to .env file!")
    print("📅 Valid until market close today")
    
    # Test the access token
    kite.set_access_token(access_token)
    profile = kite.profile()
    print(f"👤 Logged in as: {profile['user_name']}")
    print("=" * 60)
    
except Exception as e:
    error_msg = str(e)
    print(f"\n❌ Error: {error_msg}")
    
    if "invalid" in error_msg.lower() or "expired" in error_msg.lower():
        print("\n" + "=" * 60)
        print("⚠️  REQUEST_TOKEN is invalid or has expired!")
        print("=" * 60)
        print("\nRequest tokens expire quickly and can only be used once.")
        print("\nTo get a new REQUEST_TOKEN, you have two options:")
        print("\nOption 1: Automated (Recommended)")
        print("  Run: python auto_auth.py")
        print("  This will open your browser and handle everything automatically.")
        print("\nOption 2: Manual")
        print("  1. Run: python get_token.py")
        print("  2. Visit the login URL in your browser")
        print("  3. After login, copy the request_token from the redirect URL")
        print("  4. Update REQUEST_TOKEN in your .env file")
        print("  5. Run this script again")
        print("=" * 60)
    else:
        print("\nPlease check your credentials and try again.")
        print("If the problem persists, run 'python auto_auth.py' for automated authentication.")
    
    sys.exit(1)