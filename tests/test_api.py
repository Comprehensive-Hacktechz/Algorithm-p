import json
import threading
import unittest
from http.server import ThreadingHTTPServer
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from algorithm_p.api import AlgorithmAPIHandler


class AlgorithmAPITests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = ThreadingHTTPServer(("127.0.0.1", 0), AlgorithmAPIHandler)
        cls.server_thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.server_thread.start()
        cls.base_url = f"http://127.0.0.1:{cls.server.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.server_thread.join()

    def request_json(self, method, path, body=None):
        data = None if body is None else json.dumps(body).encode("utf-8")
        request = Request(
            f"{self.base_url}{path}",
            data=data,
            headers={"Content-Type": "application/json"},
            method=method,
        )
        try:
            response = urlopen(request)
        except HTTPError as error:
            response = error
        with response:
            return response.status, json.loads(response.read())

    def test_health_endpoint(self):
        status, payload = self.request_json("GET", "/health")

        self.assertEqual(status, 200)
        self.assertEqual(payload, {"status": "ok"})

    def test_decision_endpoint_returns_engine_result(self):
        status, payload = self.request_json(
            "POST",
            "/decision",
            {"prices": [10, 8, 7, 8, 10], "short_period": 2, "long_period": 3},
        )

        self.assertEqual(status, 200)
        self.assertEqual(payload["side"], "BUY")

    def test_decision_endpoint_rejects_non_object_body(self):
        status, payload = self.request_json("POST", "/decision", [10, 8, 7])

        self.assertEqual(status, 400)
        self.assertIn("error", payload)

    def test_decision_endpoint_rejects_non_array_prices(self):
        status, payload = self.request_json("POST", "/decision", {"prices": "123"})

        self.assertEqual(status, 400)
        self.assertIn("error", payload)


if __name__ == "__main__":
    unittest.main()
