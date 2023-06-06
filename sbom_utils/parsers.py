import re
from pathlib import Path


def parse_file(filepath):
    """Auto-detect file type and parse dependencies."""
    path = Path(filepath)
    if path.name in ("requirements.txt", "constraints.txt"):
        return parse_requirements(path)
    elif path.name == "package.json":
        return parse_package_json(path)
    else:
        return parse_requirements(path)


def parse_requirements(path):
    deps = []
    for line in path.read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        match = re.match(r"^([a-zA-Z0-9_.-]+)\s*==\s*([\d.]+)", line)
        if match:
            deps.append({"name": match.group(1), "version": match.group(2), "ecosystem": "pypi"})
    return deps


def parse_package_json(path):
    import json
    data = json.loads(path.read_text())
    deps = []
    for name, ver in data.get("dependencies", {}).items():
        clean = re.sub(r"[^\d.]", "", ver)
        deps.append({"name": name, "version": clean, "ecosystem": "npm"})
    return deps
