import os
import unittest
from pathlib import Path
from releaseguard.policy import load_profile, violations

ROOT = Path(__file__).resolve().parents[1]


class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.profile = load_profile(ROOT / "profiles/valid.json")

    def test_reference_configuration(self):
        self.assertEqual(violations(self.profile), [])

    def test_single_replica_rejected(self):
        self.profile["replicas"] = 1
        self.assertIn("replica count must be between 2 and 8", violations(self.profile))

    def test_excessive_timeout_rejected(self):
        self.profile["request_timeout_seconds"] = 11
        self.assertIn("request timeout must be between 1 and 10 seconds", violations(self.profile))

    def test_retry_budget_rejected(self):
        self.profile.update(request_timeout_seconds=8, max_retries=3)
        self.assertIn("worst-case retry duration exceeds request budget", violations(self.profile))

    def test_retry_budget_boundary_accepted(self):
        self.profile["request_budget_seconds"] = 14
        self.assertEqual(violations(self.profile), [])

    def test_boolean_not_valid_integer(self):
        self.profile["max_retries"] = True
        self.assertIn("max retries must be between 0 and 3", violations(self.profile))

    def test_selected_release_configuration(self):
        name = os.environ.get("RELEASE_PROFILE", "valid")
        self.assertIn(name, ("valid", "invalid"))
        candidate = load_profile(ROOT / "profiles" / (name + ".json"))
        self.assertEqual(violations(candidate), [], f"Release profile {name} violates policy")


if __name__ == "__main__":
    unittest.main()
