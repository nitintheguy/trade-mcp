from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import webbrowser
import os
from dotenv import load_dotenv
from kiteconnect import KiteConnect
import threading
import time

load_dotenv()

class TokenHandler(BaseHTTPRequestHandler):
    request_token = None
    
    def do_GET(self):
        # Parse the URL and query parameters
        parsed_url = urlparse(self.path)
        query_params = parse_qs(parsed_url.query)
        
        # Check if request_token is in the URL
        if 'request_token' in query_params:
            TokenHandler.request_token = query_params['request_token'][0]
            print("\n" + "="*60)
            print("✅ REQUEST TOKEN RECEIVED!")
            print("="*60)
            print(f"Token: {TokenHandler.request_token}")
            print("="*60)
            
            # Send response to browser
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(b"""
                <html>
                <head><title>Authentication Successful</title></head>
                <body style="font-family: Arial; text-align: center; padding: 50px;">
                    <h2 style="color: green;">✅ Authentication Successful!</h2>
                    <p>You can close this window.</p>
                    <p>Check your command prompt for the access token.</p>
                </body>
                </html>
            """)
            
            # Shutdown the server after receiving the token
            threading.Thread(target=self.server.shutdown, daemon=True).start()
        else:
            self.send_response(400)
            self.end_headers()
            self.wfile.write(b"Missing request_token")
    
    def log_message(self, format, *args):
        pass  # Suppress default logging

def auto_authenticate():
    print("🔄 AUTOMATED AUTHENTICATION FLOW")
    print("="*60)
    
    # Get credentials
    api_key = os.getenv("API_KEY")
    api_secret = os.getenv("API_SECRET")
    
    if not api_key or not api_secret:
        print("❌ Error: API_KEY or API_SECRET not found in .env file")
        return False
    
    # Initialize KiteConnect
    kite = KiteConnect(api_key=api_key)
    login_url = kite.login_url()
    
    # Start local server to catch the token
    port = 8000
    print(f"\n🚀 Starting local server on port {port}...")
    server = HTTPServer(('localhost', port), TokenHandler)
    server_thread = threading.Thread(target=server.serve_forever, daemon=True)
    server_thread.start()
    
    # Wait a moment for server to start
    time.sleep(1)
    
    # Open browser
    print(f"\n🌐 Opening browser for login...")
    print(f"📋 Login URL: {login_url}")
    webbrowser.open(login_url)
    
    print("\n⏳ Waiting for you to complete login in the browser...")
    print("   (Make sure to redirect to: http://localhost:8000)")
    
    # Wait for token (max 5 minutes)
    timeout = 300
    start_time = time.time()
    while TokenHandler.request_token is None:
        if time.time() - start_time > timeout:
            print("\n❌ Timeout: No token received within 5 minutes")
            server.shutdown()
            return False
        time.sleep(1)
    
    request_token = TokenHandler.request_token
    server.shutdown()
    
    print(f"\n🔑 Generating access token...")
    try:
        # Generate access token
        data = kite.generate_session(request_token, api_secret=api_secret)
        access_token = data["access_token"]
        
        # Save to .env
        with open('.env', 'w') as f:
            f.write(f"API_KEY={api_key}\n")
            f.write(f"API_SECRET={api_secret}\n")
            f.write(f"REQUEST_TOKEN={request_token}\n")
            f.write(f"ACCESS_TOKEN={access_token}\n")
        
        print("\n✅ SUCCESS! Tokens updated in .env file")
        print("="*60)
        
        # Test the access token
        kite.set_access_token(access_token)
        profile = kite.profile()
        print(f"👤 Logged in as: {profile['user_name']}")
        print(f"📅 Access token valid until market close")
        print("="*60)
        
        return True
        
    except Exception as e:
        print(f"\n❌ Error generating access token: {e}")
        return False

if __name__ == "__main__":
    auto_authenticate()

