from http.server import BaseHTTPRequestHandler, HTTPServer


def response(path):
    return (200, b"ok\n") if path == "/health" else (404, b"not found\n")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, body = response(self.path)
        self.send_response(status)
        self.send_header("Content-Type", "text/plain")
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
