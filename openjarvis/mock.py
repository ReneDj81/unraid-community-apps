"""Local OpenAI-compatible test endpoint. No real credentials or paid calls."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import json

class Mock(BaseHTTPRequestHandler):
    def respond(self, obj):
        data = json.dumps(obj).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        self.respond({"object":"list","data":[{"id":"gpt-4o-mini","object":"model","created":1,"owned_by":"test"}]})

    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.headers.get("Authorization") != "Bearer sk-local-test" or data["model"] != "gpt-4o-mini":
            self.send_error(400)
            return
        self.respond({"id":"chatcmpl-test","object":"chat.completion","created":1,"model":"gpt-4o-mini",
            "choices":[{"index":0,"message":{"role":"assistant","content":"mock-success"},"finish_reason":"stop"}],
            "usage":{"prompt_tokens":4,"completion_tokens":2,"total_tokens":6}})

HTTPServer(("0.0.0.0", 8080), Mock).serve_forever()
