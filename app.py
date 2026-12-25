from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import json

VERSION_FILE = Path(__file__).with_name("version.txt")


def get_status():
    version = VERSION_FILE.read_text().strip() if VERSION_FILE.exists() else "dev"
    return {"status": "ok", "version": version}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = json.dumps(get_status()).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
     # Start the HTTP server on localhost (127.0.0.1) at port 8000
    HTTPServer(("127.0.0.1", 8000), Handler).serve_forever()
