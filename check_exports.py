"""Check both export themes against the approved mark."""
from xml.etree import ElementTree as ET
from pathlib import Path

root = Path(__file__).parent
source = ET.parse(root / "tokens/mark.svg").find("{*}path")
assert source.get("fill") == "#A73C48"
for shape in ("square", "horizontal"):
    for mode in ("light", "dark"):
        svg = ET.parse(root / f"exports/ruve-{shape}-{mode}.svg")
        assert svg.find("{*}g/{*}path").attrib == source.attrib, (shape, mode)
assert (root / "exports/ruve-square-light.png").read_bytes() == (
    root / "exports/ruve-square-dark.png").read_bytes()
