"""Standard-library mobile-compatible JSON HTTP API."""

import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from .engine import TradingEngine


class AlgorithmAPIHandler(BaseHTTPRequestHandler):
    def send_json(self, status: int, payload: dict) -> None:
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path == "/health":
            self.send_json(200, {"status": "ok"})
        else:
            self.send_json(404, {"error": "Not found"})

    def do_POST(self) -> None:
        if self.path != "/decision":
            self.send_json(404, {"error": "Not found"})
            return
        try:
            length = int(self.headers.get("Content-Length", "0"))
            request = json.loads(self.rfile.read(length))
            if not isinstance(request, dict):
                raise ValueError("request body must be a JSON object")
            prices = request["prices"]
            if not isinstance(prices, list):
                raise ValueError("prices must be a JSON array")
            engine = TradingEngine(
                short_period=int(request.get("short_period", 3)),
                long_period=int(request.get("long_period", 5)),
                capital=float(request.get("capital", 10_000)),
                risk_percent=float(request.get("risk_percent", 1)),
            )
            decision = engine.decide(prices, str(request.get("symbol", "ASSET")))
            self.send_json(200, decision.as_dict())
        except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
            self.send_json(400, {"error": str(exc)})


def run(host: str = "127.0.0.1", port: int = 8080) -> None:
    server = ThreadingHTTPServer((host, port), AlgorithmAPIHandler)
    print(f"Algorithm-p API listening on http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()


if __name__ == "__main__":
    run()
