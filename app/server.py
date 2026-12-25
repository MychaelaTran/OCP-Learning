import os
import socket
from http.server import BaseHTTPRequestHandler, HTTPServer


class Hello(BaseHTTPRequestHandler):
    def do_GET(self):
        greeting = os.environ.get("GREETING", "Hello")
        message = f"{greeting} from {socket.gethostname()}!\n"
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.end_headers()
        self.wfile.write(message.encode())


print("Listening on port 8080", flush=True)
HTTPServer(("0.0.0.0", 8080), Hello).serve_forever()
