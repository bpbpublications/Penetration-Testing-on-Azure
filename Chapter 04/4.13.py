from http.server import HTTPServer, BaseHTTPRequestHandler
# Simple HTTP handler to capture traffic
class HTTPInterceptHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        # Log the intercepted request
        print(f"Intercepted GET request to {self.path}")
        # Respond with a stripped-down version of the site 
        itself.send_response(200)
        self.send_header('Content-type', 'text/html')
        self.end_headers()
        self.wfile.write(b"<html><body><h1>Fake HTTP Site</h1></body></html>")
# Set up HTTP server to intercept traffic
http_server = HTTPServer(("0.0.0.0", 8080), HTTPInterceptHandler)
print("HTTP server running on port 8080 (SSL stripping simulation)")
http_server.serve_forever()
