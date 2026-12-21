"""Merge the ontology modules into one bundle and write it in several serialisations.

    python publish/build_bundle.py [--src ontology] [--out build] [--check]

Writes <out>/bacf.ttl, bacf.jsonld, bacf.owl (RDF/XML), bacf.nt. The header comes from
<src>/index.ttl; its owl:imports are replaced by the content of the modules, and the module
headers (owl:Ontology nodes other than the main one) are dropped. --check validates
examples/*.ttl against the bundle with pyshifty (SHACL) and fails on violations.

Dependencies: rdflib (pyshifty for --check).
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from rdflib import Graph, URIRef
from rdflib.namespace import OWL, RDF

MAIN = URIRef("https://w3id.org/bacf")
FORMATS = {"bacf.ttl": "turtle", "bacf.jsonld": "json-ld", "bacf.owl": "xml", "bacf.nt": "nt"}
REPO = Path(__file__).resolve().parents[1]


def module_files(src: Path) -> list[Path]:
    """All modules: every *.ttl below src except index.ttl."""
    return sorted(p for p in src.rglob("*.ttl") if p.name != "index.ttl")


def build(src: Path) -> Graph:
    bundle = Graph()
    bundle.parse(src / "index.ttl")
    for path in module_files(src):
        g = Graph()
        g.parse(path)
        for onto in set(g.subjects(RDF.type, OWL.Ontology)) - {MAIN}:
            g.remove((onto, None, None))
        bundle += g
    bundle.remove((MAIN, OWL.imports, None))
    bundle.bind("bacf", "https://w3id.org/bacf#")
    return bundle


def write(bundle: Graph, out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    for name, fmt in FORMATS.items():
        bundle.serialize(out / name, format=fmt, encoding="utf-8")


def check(bundle: Graph, examples: Path) -> bool:
    """SHACL-validate every example against the bundle (data closed under the bundle's RDFS axioms
    is not computed here; the examples use the asserted classes and properties directly)."""
    import shifty

    ok = True
    for path in sorted(examples.glob("*.ttl")):
        data = Graph()
        data.parse(path)
        data += bundle
        conforms, _, text = shifty.validate(data, shacl_graph=bundle, graph_mode="data", infer=False)
        print(f"{'ok  ' if conforms else 'FAIL'} {path.name}")
        if not conforms:
            print(text)
            ok = False
    return ok


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--src", type=Path, default=REPO / "ontology")
    ap.add_argument("--out", type=Path, default=REPO / "build")
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args(argv)

    bundle = build(args.src)
    write(bundle, args.out)
    print(f"bundle: {len(bundle)} triples -> {args.out}")
    if args.check and not check(bundle, REPO / "examples"):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
