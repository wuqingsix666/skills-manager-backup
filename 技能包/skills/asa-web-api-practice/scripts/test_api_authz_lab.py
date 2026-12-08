"""Observable HTTP regressions on our own read-only two-account fixture."""
import unittest
from api_authz_lab import local_server, fetch, NOTES


class AuthorizationPracticeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.context = local_server(fixed=True)
        cls.origin = cls.context.__enter__()

    @classmethod
    def tearDownClass(cls):
        cls.context.__exit__(None, None, None)

    def test_anonymous_is_401_without_note(self):
        status, body = fetch(self.origin, "/notes/alpha")
        self.assertEqual(status, 401)
        self.assertNotIn("text", body)

    def test_unknown_credential_is_401(self):
        self.assertEqual(fetch(self.origin, "/notes/alpha", "Bearer invalid-fixture")[0], 401)

    def test_alice_reads_own_note(self):
        status, body = fetch(self.origin, "/notes/alpha", "Bearer fixture-alice")
        self.assertEqual(status, 200)
        self.assertEqual(body, NOTES["alpha"])

    def test_bob_reads_own_note(self):
        status, body = fetch(self.origin, "/notes/bravo", "Bearer fixture-bob")
        self.assertEqual(status, 200)
        self.assertEqual(body["owner"], "bob")

    def test_alice_cannot_read_bob_note(self):
        status, body = fetch(self.origin, "/notes/bravo", "Bearer fixture-alice")
        self.assertEqual(status, 403)
        self.assertEqual(body, {"error": "forbidden"})

    def test_bob_cannot_read_alice_note(self):
        self.assertEqual(fetch(self.origin, "/notes/alpha", "Bearer fixture-bob")[0], 403)

    def test_client_identity_header_does_not_change_owner(self):
        self.assertEqual(fetch(self.origin, "/notes/bravo", "Bearer fixture-alice",
                               asserted_identity="bob")[0], 403)

    def test_route_and_object_boundaries(self):
        for path in ("/notes/absent", "/notes/alpha-extra", "/notes/alpha/", "/other/alpha",
                     "/notes/%61lpha", "/notes/alpha?owner=bob"):
            with self.subTest(path=path):
                self.assertEqual(fetch(self.origin, path, "Bearer fixture-alice")[0], 404)

    def test_write_method_is_rejected(self):
        status, body = fetch(self.origin, "/notes/alpha", "Bearer fixture-alice", method="POST")
        self.assertEqual(status, 405)
        self.assertEqual(body, {"error": "read_only_fixture"})

    def test_vulnerable_fixture_exposes_only_synthetic_cross_owner_record(self):
        with local_server(fixed=False) as origin:
            status, body = fetch(origin, "/notes/bravo", "Bearer fixture-alice")
            self.assertEqual(status, 200)
            self.assertEqual(body["owner"], "bob")
            self.assertEqual(body["text"], "synthetic bob note")

    def test_fixture_cannot_be_turned_into_an_external_target_client(self):
        for origin in ("https://127.0.0.1:1234", "http://example.invalid:1234",
                       "http://localhost:1234", "http://127.0.0.1:1234/path",
                       "http://user@127.0.0.1:1234", "http://127.0.0.1"):
            with self.subTest(origin=origin), self.assertRaises(ValueError):
                fetch(origin, "/notes/alpha")


if __name__ == "__main__":
    unittest.main(verbosity=2)
