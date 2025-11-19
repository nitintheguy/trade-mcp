from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
import webbrowser

class TokenHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Parse the URL and query parameters
        parsed_url = urlparse(self.path)
        query_params = parse_qs(parsed_url.query)
        
        # Check if request_token is in the URL
        if 'request_token' in query_params:
            request_token = query_params['request_token'][0]
            print("\n" + "="*50)
            print("✅ REQUEST TOKEN RECEIVED!")
            print("="*50)
            print(f"Your request token: {request_token}")
            print("="*50)
            print("\nCopy this token and update your .env file:")
            print(f"REQUEST_TOKEN={request_token}")
            print("="*50)
            
            # Send response to browser
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(b"""
                <html>
                <body>
                    <h2>Authentication Successful!</h2>
                    <p>Check your command prompt for the request token.</p>
                    <p>You can close this window.</p>
                </body>
                </html>
            """)
            
            # Shutdown the server after receiving the token
            import threading
            threading.Thread(target=self.server.shutdown).start()
        else:
            self.send_response(400)
            self.end_headers()
            self.wfile.write(b"Missing request_token")
    
    def log_message(self, format, *args):
        pass  # Suppress default logging

def start_server(port=8000):
    print(f"🚀 Starting server on http://localhost:{port}")
    print("Waiting for authentication...")
    server = HTTPServer(('localhost', port), TokenHandler)
    server.serve_forever()

if __name__ == "__main__":
    start_server()