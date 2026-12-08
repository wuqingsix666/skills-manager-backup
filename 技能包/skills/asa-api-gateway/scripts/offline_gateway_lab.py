#!/usr/bin/env python3
"""Original, synthetic gateway concept model; no network or vendor runtime.

Run with --demo for observable requests. Test with test_offline_gateway_lab.py.
The public demo credentials are fixtures, not authentication for a real service.
"""

import argparse
import json
import math
from dataclasses import dataclass, field
from typing import Callable


@dataclass(frozen=True)
class Principal:
    identity: str
    permissions: frozenset[str]


@dataclass(frozen=True)
class Route:
    name: str
    path: str
    methods: frozenset[str]
    permission: str
    backend: str


@dataclass(frozen=True)
class Request:
    method: str
    path: str
    credential: str | None = None
    asserted_identity: str | None = None


@dataclass(frozen=True)
class Response:
    status: int
    body: dict[str, str]
    headers: dict[str, str] = field(default_factory=dict)


class ManualClock:
    """Controlled monotonic seconds; tests advance time without sleeping."""

    def __init__(self, value: float = 0.0):
        if not math.isfinite(value) or value < 0:
            raise ValueError("clock must be finite and nonnegative")
        self.value = value

    def __call__(self) -> float:
        return self.value

    def advance(self, seconds: float) -> None:
        if not math.isfinite(seconds) or seconds < 0:
            raise ValueError("clock advance must be finite and nonnegative")
        candidate = self.value + seconds
        if not math.isfinite(candidate):
            raise ValueError("clock overflow")
        self.value = candidate


class FixedWindowLimiter:
    """Single-process, per-(verified identity, route) fixed-window counter.

    Windows are [n * window_seconds, (n + 1) * window_seconds), measured
    from the supplied monotonic clock's zero. Only allowed requests consume.
    This intentionally has no persistence, concurrency or distributed support.
    """

    def __init__(self, clock: Callable[[], float], limit: int = 2,
                 window_seconds: float = 10.0):
        if isinstance(limit, bool) or not isinstance(limit, int) or limit <= 0:
            raise ValueError("limit must be a positive integer")
        if not math.isfinite(window_seconds) or window_seconds <= 0:
            raise ValueError("window must be finite and positive")
        self.clock = clock
        self.limit = limit
        self.window_seconds = window_seconds
        self.counters: dict[tuple[str, str], tuple[int, int]] = {}
        self.last_time: float | None = None

    def consume(self, key: tuple[str, str]) -> tuple[bool, int]:
        now = self.clock()
        if not math.isfinite(now) or now < 0:
            raise ValueError("clock must be finite and nonnegative")
        if self.last_time is not None and now < self.last_time:
            raise ValueError("clock must not move backwards")
        self.last_time = now
        index = math.floor(now / self.window_seconds)
        stored_index, count = self.counters.get(key, (index, 0))
        if stored_index != index:
            count = 0
        if count >= self.limit:
            remaining = (index + 1) * self.window_seconds - now
            return False, max(1, math.ceil(remaining))
        self.counters[key] = (index, count + 1)
        return True, 0


class OfflineGateway:
    """Explicit teaching order: exact route -> authn -> authz -> limit -> hit."""

    def __init__(self, clock: Callable[[], float]):
        self.routes = (
            Route("orders", "/api/orders", frozenset({"GET"}),
                  "orders:read", "orders-demo"),
            Route("profile", "/api/profile", frozenset({"GET"}),
                  "profile:read", "profile-demo"),
            Route("admin", "/api/admin", frozenset({"GET"}),
                  "admin:read", "admin-demo"),
        )
        reader = frozenset({"orders:read", "profile:read"})
        self.credentials = {
            "demo-alice": Principal("alice", reader),
            "demo-alice-alternate": Principal("alice", reader),
            "demo-bob": Principal("bob", reader),
            "demo-admin": Principal("admin", reader | {"admin:read"}),
        }
        self.limiter = FixedWindowLimiter(clock)
        self.backend_hits: list[dict[str, str]] = []

    def handle(self, request: Request) -> Response:
        # Input is a parsed path, not a full URL: no rewrite/decoding/query parsing.
        if not request.path.startswith("/") or "?" in request.path or "#" in request.path:
            return Response(400, {"error": "expected_parsed_path"})
        matching = [route for route in self.routes if route.path == request.path]
        if not matching:
            return Response(404, {"error": "route_not_found"})
        route = next((route for route in matching if request.method in route.methods), None)
        if route is None:
            allowed = sorted({method for item in matching for method in item.methods})
            return Response(405, {"error": "method_not_allowed"}, {"Allow": ", ".join(allowed)})
        principal = self.credentials.get(request.credential)
        if principal is None:
            return Response(401, {"error": "unauthenticated"},
                            {"WWW-Authenticate": 'DemoKey realm="offline-lab"'})
        # asserted_identity is intentionally ignored; only verified mapping counts.
        if route.permission not in principal.permissions:
            return Response(403, {"error": "permission_denied"})
        allowed, retry_after = self.limiter.consume((principal.identity, route.name))
        if not allowed:
            return Response(429, {"error": "rate_limited"}, {"Retry-After": str(retry_after)})
        hit = {"route": route.name, "backend": route.backend,
               "identity": principal.identity, "path": request.path}
        self.backend_hits.append(hit)
        return Response(200, dict(hit))


def demo() -> None:
    clock = ManualClock()
    gateway = OfflineGateway(clock)
    scenarios = (
        ("missing credential", Request("GET", "/api/orders")),
        ("permission denied", Request("GET", "/api/admin", "demo-alice")),
        ("orders first", Request("GET", "/api/orders", "demo-alice")),
        ("orders second", Request("GET", "/api/orders", "demo-alice")),
        ("orders limited", Request("GET", "/api/orders", "demo-alice")),
        ("bob separate", Request("GET", "/api/orders", "demo-bob")),
        ("exact path only", Request("GET", "/api/orders-extra", "demo-alice")),
        ("wrong method", Request("POST", "/api/orders", "demo-alice")),
    )
    for label, request in scenarios:
        response = gateway.handle(request)
        print(json.dumps({"scenario": label, "status": response.status,
                          "headers": response.headers, "body": response.body}))
    clock.advance(10)
    response = gateway.handle(Request("GET", "/api/orders", "demo-alice"))
    print(json.dumps({"scenario": "window recovered", "status": response.status,
                      "body": response.body, "total_backend_hits": len(gateway.backend_hits)}))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true", help="run synthetic, offline requests")
    args = parser.parse_args()
    if args.demo:
        demo()
    else:
        parser.print_help()
