#!/usr/bin/env python3
"""Observable contract tests; standard library only, no I/O or wall-clock sleeps."""

import unittest

from offline_gateway_lab import FixedWindowLimiter, ManualClock, OfflineGateway, Request


class GatewayBehaviorTests(unittest.TestCase):
    def setUp(self):
        self.clock = ManualClock()
        self.gateway = OfflineGateway(self.clock)

    def request(self, path="/api/orders", credential="demo-alice", method="GET", asserted=None):
        return self.gateway.handle(Request(method, path, credential, asserted))

    def assert_denied_without_backend(self, response, status):
        self.assertEqual(response.status, status)
        self.assertEqual(self.gateway.backend_hits, [])

    def test_missing_credential_is_401(self):
        response = self.request(credential=None)
        self.assert_denied_without_backend(response, 401)
        self.assertIn("WWW-Authenticate", response.headers)

    def test_unknown_credential_is_401(self):
        self.assert_denied_without_backend(self.request(credential="not-a-demo-key"), 401)

    def test_asserted_identity_cannot_authenticate(self):
        self.assert_denied_without_backend(self.request(credential=None, asserted="admin"), 401)

    def test_asserted_identity_cannot_escalate_permissions(self):
        self.assert_denied_without_backend(self.request("/api/admin", asserted="admin"), 403)

    def test_authenticated_reader_is_denied_admin_route(self):
        self.assert_denied_without_backend(self.request("/api/admin"), 403)

    def test_admin_can_reach_admin_backend(self):
        response = self.request("/api/admin", credential="demo-admin")
        self.assertEqual(response.status, 200)
        self.assertEqual(response.body["backend"], "admin-demo")
        self.assertEqual(response.body["identity"], "admin")
        self.assertEqual(len(self.gateway.backend_hits), 1)

    def test_exact_route_selects_expected_backend(self):
        response = self.request("/api/profile")
        self.assertEqual(response.status, 200)
        self.assertEqual(response.body, {"route": "profile", "backend": "profile-demo",
                                         "identity": "alice", "path": "/api/profile"})
        self.assertNotIn("demo-alice", str(self.gateway.backend_hits))

    def test_unknown_route_is_404_before_authentication(self):
        self.assert_denied_without_backend(self.request("/absent", credential=None), 404)

    def test_nearby_paths_do_not_match(self):
        for path in ("/api/orders-extra", "/api/orders/42", "/api/orders/",
                     "/API/orders", "//api/orders", "/api/%6frders"):
            with self.subTest(path=path):
                self.assert_denied_without_backend(self.request(path), 404)

    def test_wrong_method_is_405_with_allow(self):
        response = self.request(method="POST")
        self.assert_denied_without_backend(response, 405)
        self.assertEqual(response.headers, {"Allow": "GET"})

    def test_url_query_fragment_are_not_parsed_paths(self):
        for path in ("https://example.invalid/api/orders", "/api/orders?a=1", "/api/orders#x"):
            with self.subTest(path=path):
                self.assert_denied_without_backend(self.request(path), 400)

    def test_authentication_and_permission_denials_do_not_consume(self):
        self.request(credential=None)
        self.request(credential="unknown")
        self.request("/api/admin")
        self.assertEqual(self.gateway.limiter.counters, {})
        self.assertEqual([self.request().status for _ in range(3)], [200, 200, 429])

    def test_route_and_method_denials_do_not_consume(self):
        self.request("/absent")
        self.request(method="POST")
        self.assertEqual(self.gateway.limiter.counters, {})
        self.assertEqual([self.request().status for _ in range(3)], [200, 200, 429])

    def test_third_allowed_identity_request_is_429_without_new_hit(self):
        self.request()
        self.request()
        response = self.request()
        self.assertEqual(response.status, 429)
        self.assertEqual(response.headers, {"Retry-After": "10"})
        self.assertEqual(len(self.gateway.backend_hits), 2)

    def test_rejected_rate_limit_request_does_not_increment(self):
        for _ in range(5):
            self.request()
        self.assertEqual(self.gateway.limiter.counters[("alice", "orders")], (0, 2))
        self.assertEqual(len(self.gateway.backend_hits), 2)

    def test_different_identity_has_separate_limit(self):
        self.assertEqual([self.request().status for _ in range(3)], [200, 200, 429])
        self.assertEqual([self.request(credential="demo-bob").status for _ in range(3)],
                         [200, 200, 429])

    def test_different_route_has_separate_limit(self):
        self.assertEqual([self.request().status for _ in range(3)], [200, 200, 429])
        self.assertEqual([self.request("/api/profile").status for _ in range(3)],
                         [200, 200, 429])

    def test_two_credentials_of_same_identity_share_limit(self):
        self.assertEqual(self.request().status, 200)
        self.assertEqual(self.request(credential="demo-alice-alternate").status, 200)
        self.assertEqual(self.request().status, 429)

    def test_retry_after_rounds_remaining_time_up(self):
        self.request()
        self.request()
        self.clock.advance(2.01)
        self.assertEqual(self.request().headers["Retry-After"], "8")

    def test_recovery_at_exact_window_boundary(self):
        self.request()
        self.request()
        self.clock.advance(9.99)
        self.assertEqual(self.request().headers["Retry-After"], "1")
        self.clock.advance(0.01)
        self.assertEqual(self.request().status, 200)
        self.assertEqual(self.gateway.limiter.counters[("alice", "orders")], (1, 1))

    def test_fixed_window_permits_boundary_burst(self):
        self.clock.advance(9.9)
        self.assertEqual([self.request().status for _ in range(3)], [200, 200, 429])
        self.clock.advance(0.1)
        self.assertEqual([self.request().status for _ in range(3)], [200, 200, 429])
        self.assertEqual(len(self.gateway.backend_hits), 4)

    def test_separate_instances_are_not_a_shared_limit(self):
        second_gateway = OfflineGateway(self.clock)
        self.assertEqual([self.request().status for _ in range(3)], [200, 200, 429])
        self.assertEqual(second_gateway.handle(Request("GET", "/api/orders", "demo-alice")).status,
                         200)


class ClockAndConfigurationTests(unittest.TestCase):
    def test_manual_clock_rejects_backward_advance(self):
        clock = ManualClock(2)
        with self.assertRaises(ValueError):
            clock.advance(-1)
        self.assertEqual(clock(), 2)

    def test_manual_clock_rejects_nonfinite_or_negative_start(self):
        for value in (float("nan"), float("inf"), -1):
            with self.subTest(value=value), self.assertRaises(ValueError):
                ManualClock(value)

    def test_limiter_detects_backwards_external_clock(self):
        now = [2.0]
        limiter = FixedWindowLimiter(lambda: now[0])
        limiter.consume(("alice", "orders"))
        now[0] = 1.0
        with self.assertRaises(ValueError):
            limiter.consume(("alice", "orders"))
        self.assertEqual(limiter.counters[("alice", "orders")], (0, 1))

    def test_limiter_rejects_invalid_clock_without_counter_mutation(self):
        for value in (float("nan"), float("inf"), -1):
            with self.subTest(value=value):
                limiter = FixedWindowLimiter(lambda: value)
                with self.assertRaises(ValueError):
                    limiter.consume(("alice", "orders"))
                self.assertEqual(limiter.counters, {})

    def test_invalid_limit_and_window_are_rejected(self):
        for value in (0, -1, 1.5, True):
            with self.subTest(limit=value), self.assertRaises(ValueError):
                FixedWindowLimiter(ManualClock(), limit=value)
        for value in (0, -1, float("nan"), float("inf")):
            with self.subTest(window=value), self.assertRaises(ValueError):
                FixedWindowLimiter(ManualClock(), window_seconds=value)


if __name__ == "__main__":
    unittest.main(verbosity=2)
