"""Automated tests for the Cats vs Dogs app (run in the CI/CD pipeline).

Starts app.py on a free port and checks the main HTTP endpoints.
Standard library only: python -m unittest discover -s app/tests -v
"""
import json
import os
import socket
import subprocess
import sys
import time
import unittest
import urllib.error
import urllib.request
from pathlib import Path

APP = Path(__file__).resolve().parents[1] / "app.py"


def free_port():
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class CatsDogsAppTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.port = free_port()
        env = dict(os.environ, PORT=str(cls.port), APP_VERSION="test", REDIS_HOST="",
                   PYTHONUTF8="1")             # app logs emoji; needed on Windows
        cls.proc = subprocess.Popen([sys.executable, str(APP)], env=env,
                                    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        for _ in range(50):                       # wait up to 5 s for the server
            if cls.proc.poll() is not None:
                raise RuntimeError("app exited during startup")
            try:
                cls.get("/healthz")
                return
            except OSError:
                time.sleep(0.1)
        raise RuntimeError("app did not start")

    @classmethod
    def tearDownClass(cls):
        cls.proc.terminate()
        cls.proc.wait(timeout=5)

    @classmethod
    def get(cls, path):
        with urllib.request.urlopen(f"http://127.0.0.1:{cls.port}{path}", timeout=3) as r:
            return r.status, r.read().decode("utf-8")

    def test_health_endpoints(self):
        self.assertEqual(self.get("/healthz")[0], 200)
        self.assertEqual(self.get("/readyz")[0], 200)

    def test_home_page_served(self):
        status, body = self.get("/")
        self.assertEqual(status, 200)
        self.assertIn("<html", body.lower())

    def test_info_reports_version(self):
        info = json.loads(self.get("/api/info")[1])
        self.assertEqual(info["version"], "test")
        self.assertEqual([o["id"] for o in info["options"]], ["cats", "dogs"])

    def test_vote_is_counted(self):
        before = json.loads(self.get("/api/results")[1])["results"]["cats"]
        self.get("/api/vote?option=cats")
        after = json.loads(self.get("/api/results")[1])["results"]["cats"]
        self.assertEqual(after, before + 1)

    def test_unknown_option_rejected(self):
        with self.assertRaises(urllib.error.HTTPError) as ctx:
            self.get("/api/vote?option=hamsters")
        self.assertEqual(ctx.exception.code, 400)


if __name__ == "__main__":
    unittest.main()
