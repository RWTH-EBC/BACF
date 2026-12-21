"""BACF – Building Automation Control Functions (skeleton; design in docs/concept.md §5)."""
from pathlib import Path

NAMESPACE = "https://w3id.org/bacf#"

_HERE = Path(__file__).resolve().parent
# Installed wheel: ontology shipped as package data; source checkout: repo-level ontology/.
ONTOLOGY_DIR = _HERE / "ontology" if (_HERE / "ontology").is_dir() else _HERE.parents[2] / "ontology"

__version__ = "0.1.0.dev0"
