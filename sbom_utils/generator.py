import json
import uuid
from datetime import datetime


def generate_sbom(dependencies, tool_name="sbom-utils", tool_version="0.1.0"):
    """Generate a CycloneDX 1.4 SBOM from a list of dependencies."""
    components = []
    for dep in dependencies:
        component = {
            "type": "library",
            "name": dep["name"],
            "version": dep.get("version", "unknown"),
            "purl": _build_purl(dep),
        }
        if dep.get("license"):
            component["licenses"] = [{"license": {"id": dep["license"]}}]
        components.append(component)

    return {
        "bomFormat": "CycloneDX",
        "specVersion": "1.4",
        "serialNumber": f"urn:uuid:{uuid.uuid4()}",
        "version": 1,
        "metadata": {
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "tools": [{"name": tool_name, "version": tool_version}],
        },
        "components": components,
    }


def _build_purl(dep):
    ecosystem = dep.get("ecosystem", "pypi")
    name = dep["name"]
    version = dep.get("version", "")
    return f"pkg:{ecosystem}/{name}@{version}" if version else f"pkg:{ecosystem}/{name}"
