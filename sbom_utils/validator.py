REQUIRED_FIELDS = ["bomFormat", "specVersion", "components"]
SUPPORTED_FORMATS = ["CycloneDX"]
SUPPORTED_VERSIONS = ["1.4", "1.5"]


def validate_sbom(sbom):
    """Validate a CycloneDX SBOM document. Returns list of errors."""
    errors = []

    for field in REQUIRED_FIELDS:
        if field not in sbom:
            errors.append(f"Missing required field: {field}")

    if sbom.get("bomFormat") not in SUPPORTED_FORMATS:
        errors.append(f"Unsupported format: {sbom.get('bomFormat')}")

    if sbom.get("specVersion") not in SUPPORTED_VERSIONS:
        errors.append(f"Unsupported spec version: {sbom.get('specVersion')}")

    for idx, comp in enumerate(sbom.get("components", [])):
        if "name" not in comp:
            errors.append(f"Component {idx}: missing name")
        if "type" not in comp:
            errors.append(f"Component {idx}: missing type")

    return errors
