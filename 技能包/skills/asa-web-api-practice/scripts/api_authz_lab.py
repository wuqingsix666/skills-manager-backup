"""Original two-account HTTP exercise. Only starts self-owned loopback fixtures."""
from contextlib import contextmanager
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import argparse
import json
import re
import threading
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import Request, build_opener, ProxyHandler, HTTPRedirectHandler

IDENTITIES = {"Bearer fixture-alice": "alice", "Bearer fixture-bob": "bob"}
NOTES = {
    "alpha": {"id": "alpha", "owner": "alice", "text": "synthetic alice note"},
    "bravo": {"id": "bravo", "owner": "bob", "text": "synthetic bob note"},
}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *_args, **_kwargs):
        return None


@contextmanager
def local_server(*, fixed: bool):
    """No target URL/port option; OS selects an ephemeral IPv4 loopback port."""
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *_):
            pass

        def reply(self, status, data):
            payload = json.dumps(data, sort_keys=True).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(payload)))
            self.send_header("Connection", "close")
            if status == 405:
                self.send_header("Allow", "GET")
            self.end_headers()
            self.wfile.write(payload)

        def do_POST(self):
            self.reply(405, {"error": "read_only_fixture"})

        def do_GET(self):
            parsed = urlsplit(self.path)
            route = re.fullmatch(r"/notes/([a-z]+)", parsed.path)
            if parsed.query or parsed.fragment or not route:
                return self.reply(404, {"error": "not_found"})
            identity = IDENTITIES.get(self.headers.get("Authorization"))
            if identity is None:
                return self.reply(401, {"error": "unauthenticated"})
            note = NOTES.get(route.group(1))
            if note is None:
                return self.reply(404, {"error": "not_found"})
            if fixed and note["owner"] != identity:
                return self.reply(403, {"error": "forbidden"})
            self.reply(200, note)

    server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
    server.daemon_threads = True
    worker = threading.Thread(target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True)
    worker.start()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}"
    finally:
        server.shutdown()
        server.server_close()
        worker.join(timeout=2)
        if worker.is_alive():
            raise RuntimeError("Fixture did not stop")


def fetch(base, path, authorization=None, *, method="GET", asserted_identity=None):
    """No proxy or redirects; addresses remain the exercise's loopback server."""
    origin = urlsplit(base)
    if (origin.scheme != "http" or origin.hostname != "127.0.0.1" or
            origin.username or origin.password or origin.path or origin.query or origin.fragment or
            origin.port is None):
        raise ValueError("Only the fixture loopback origin is accepted")
    if not path.startswith("/") or path.startswith("//") or "\r" in path or "\n" in path:
        raise ValueError("Expected a local fixture path")
    headers = {}
    if authorization is not None:
        headers["Authorization"] = authorization
    if asserted_identity is not None:
        headers["X-Lab-Identity"] = asserted_identity
    request = Request(base + path, headers=headers, method=method)
    opener = build_opener(ProxyHandler({}), NoRedirect())
    try:
        response = opener.open(request, timeout=2)
    except HTTPError as error:
        response = error
    with response:
        data = response.read(4097)
        if len(data) > 4096:
            raise ValueError("Fixture response exceeds budget")
        return response.status, json.loads(data.decode("utf-8"))


def demo():
    matrix = (
        ("anonymous", "/notes/alpha", None),
        ("alice-own", "/notes/alpha", "Bearer fixture-alice"),
        ("alice-cross-owner", "/notes/bravo", "Bearer fixture-alice"),
        ("bob-own", "/notes/bravo", "Bearer fixture-bob"),
    )
    for fixed in (False, True):
        with local_server(fixed=fixed) as origin:
            for case, path, identity in matrix:
                status, payload = fetch(origin, path, identity)
                print(json.dumps({"fixture": "fixed" if fixed else "vulnerable", "case": case,
                                  "request": {"method": "GET", "path": path},
                                  "status": status, "response": payload,
                                  "authority": "synthetic_local_fixture"}, sort_keys=True))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true")
    args = parser.parse_args()
    if args.demo:
        demo()
    else:
        parser.print_help()
