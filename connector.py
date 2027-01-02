"""A read-only, simulated connector; contains no hardware or network transport."""
import copy
import json
from pathlib import Path
from jsonschema import Draft202012Validator

SCHEMA = Path(__file__).resolve().parent / "schema" / "connector.schema.json"

class ConnectorDenied(RuntimeError):
    """The simulated request was refused."""

def validate_metadata(entry):
    return Draft202012Validator(json.loads(SCHEMA.read_text())).is_valid(entry)

class DemoConnector:
    def __init__(self, metadata, grants=()):
        if not validate_metadata(metadata) or metadata["status"] != "simulation-tested":
            raise ConnectorDenied("Metadata invalid or not simulation-tested")
        self._entry = copy.deepcopy(metadata)
        self._grants = frozenset(grants)

    def invoke(self, operation):
        if (operation not in self._entry["capabilities"]
                or operation not in self._grants):
            raise ConnectorDenied("Unsupported or ungranted capability")
        if operation == "describe-capabilities":
            return {"mode": "simulation-only", "capabilities": list(self._entry["capabilities"])}
        if operation == "read-status":
            return {"mode": "simulation-only", "state": "demo-idle"}
        raise ConnectorDenied("Unsupported operation")
