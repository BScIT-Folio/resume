"""Build the resume and view it at http://127.0.0.1:8000 : python serve.py [port]

The page is rendered on each request (restart after editing the data).
"""
import sys
from http.server import BaseHTTPRequestHandler, HTTPServer

import build


class ResumeHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path.split("?")[0] != "/":
            self.send_error(404)
            return
        body = build.render().encode("utf-8")
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    print(f"Resume at http://127.0.0.1:{port} (Ctrl+C to stop)")
    try:
        HTTPServer(("127.0.0.1", port), ResumeHandler).serve_forever()
    except KeyboardInterrupt:
        pass
