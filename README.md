# sbom-utils

Python utilities for generating and validating CycloneDX Software Bill of Materials (SBOM).

## Install

```bash
pip install sbom-utils
```

## Usage

```python
from sbom_utils import generate_sbom, validate_sbom

sbom = generate_sbom("requirements.txt")
validate_sbom(sbom)
```

## CLI

```bash
sbom-utils generate --file requirements.txt --output sbom.json
sbom-utils validate --file sbom.json
```

## License

MIT
