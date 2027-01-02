import json
import unittest
from pathlib import Path
from connector import DemoConnector, ConnectorDenied, validate_metadata

ROOT = Path(__file__).resolve().parents[1]
class ConnectorTests(unittest.TestCase):
    def setUp(self):
        self.entry = json.loads((ROOT / "examples/demo-connector.json").read_text())
    def test_metadata(self):
        self.assertTrue(validate_metadata(self.entry))
    def test_status(self):
        self.assertEqual(DemoConnector(self.entry, ["read-status"]).invoke("read-status")["state"], "demo-idle")
    def test_capabilities(self):
        self.assertEqual(DemoConnector(self.entry, ["describe-capabilities"]).invoke("describe-capabilities")["mode"], "simulation-only")
    def test_default_deny(self):
        with self.assertRaises(ConnectorDenied):
            DemoConnector(self.entry).invoke("read-status")
    def test_unsupported_even_if_granted(self):
        with self.assertRaises(ConnectorDenied):
            DemoConnector(self.entry, ["move"]).invoke("move")
    def test_revoked(self):
        self.entry["status"] = "revoked"
        with self.assertRaises(ConnectorDenied):
            DemoConnector(self.entry)
    def test_no_physical_mode(self):
        self.entry["mode"] = "physical"
        self.assertFalse(validate_metadata(self.entry))
    def test_no_certification_claim(self):
        self.entry["status"] = "manufacturer-approved"
        self.assertFalse(validate_metadata(self.entry))
    def test_no_missing_evidence(self):
        self.entry["evidence"] = "none"
        self.assertFalse(validate_metadata(self.entry))
    def test_copy_metadata(self):
        c = DemoConnector(self.entry, ["read-status"])
        self.entry["capabilities"].clear()
        self.assertEqual(c.invoke("read-status")["state"], "demo-idle")
if __name__ == "__main__":
    unittest.main()
