from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import os
from urllib.parse import urlsplit


class RequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        path = urlsplit(self.path).path

        if path == "/chao":
            app_env = os.getenv("APP_ENV", "Sin definir")
            self.respond(f"Chao {app_env}", 200)
        elif path == "/live":
            self.respond("OK", 200)
        else:
            self.respond(f"No existe el path indicado: {path}", 404)

    def respond(self, body, status):
        content = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(content)))
        self.end_headers()
        self.wfile.write(content)

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    server = ThreadingHTTPServer(("0.0.0.0", 8080), RequestHandler)
    server.serve_forever()
