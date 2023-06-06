import json
import click
from sbom_utils.generator import generate_sbom
from sbom_utils.validator import validate_sbom
from sbom_utils.parsers import parse_file


@click.group()
def main():
    """sbom-utils - CycloneDX SBOM utilities."""
    pass


@main.command()
@click.option("--file", "-f", required=True, help="Dependency file to parse")
@click.option("--output", "-o", default="-", help="Output file (- for stdout)")
def generate(file, output):
    """Generate a CycloneDX SBOM from a dependency file."""
    deps = parse_file(file)
    sbom = generate_sbom(deps)
    content = json.dumps(sbom, indent=2)
    if output == "-":
        click.echo(content)
    else:
        with open(output, "w") as f:
            f.write(content)
        click.echo(f"SBOM written to {output}")


@main.command()
@click.option("--file", "-f", required=True, help="SBOM JSON file to validate")
def validate(file):
    """Validate a CycloneDX SBOM file."""
    with open(file) as f:
        sbom = json.load(f)
    errors = validate_sbom(sbom)
    if errors:
        for e in errors:
            click.echo(f"ERROR: {e}", err=True)
        raise SystemExit(1)
    click.echo("SBOM is valid.")
