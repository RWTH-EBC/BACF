"""Build the GitHub Pages site (never committed; run by .github/workflows/pages.yml).

    python publish/build_site.py [--out _site]

Layout (see publish/w3id/.htaccess for the URLs that point here):
    _site/index.html                     docs of the working tree (latest)
    _site/bacf.{ttl,jsonld,owl,nt}       latest bundle
    _site/modules/<path>.ttl             latest modules, e.g. modules/functions/control.ttl
    _site/<version>/...                  same set for every git tag v<version> (frozen)
    _site/versions.html, 404.html, .nojekyll

Every deploy replaces the whole site, so all tagged versions are rebuilt from git each time.
Dependencies: rdflib, git (optional: without a repository only latest is built), pylode (optional,
needs Python >= 3.11; without it a minimal index.html is written).
"""
from __future__ import annotations

import argparse
import html
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
from io import BytesIO
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_bundle  # noqa: E402

REPO = Path(__file__).resolve().parents[1]
TAG = re.compile(r"^v(\d+\.\d+\.\d+)$")


def docs(bundle_ttl: Path, out_html: Path, title: str) -> None:
    try:
        from pylode import OntDoc

        OntDoc(ontology=str(bundle_ttl)).make_html(destination=str(out_html))
    except Exception as exc:  # pylode missing or failed: keep the site deployable
        print(f"pylode unavailable ({exc}); writing minimal index.html")
        out_html.write_text(
            f"<!doctype html><meta charset='utf-8'><title>{html.escape(title)}</title>"
            f"<h1>{html.escape(title)}</h1><p><a href='bacf.ttl'>Turtle</a> · "
            f"<a href='bacf.jsonld'>JSON-LD</a> · <a href='bacf.owl'>RDF/XML</a> · "
            f"<a href='bacf.nt'>N-Triples</a> · <a href='versions.html'>versions</a></p>",
            encoding="utf-8")


def build_version(src: Path, out: Path, title: str) -> None:
    bundle = build_bundle.build(src)
    build_bundle.write(bundle, out)
    for path in build_bundle.module_files(src):
        target = out / "modules" / path.relative_to(src)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, target)
    docs(out / "bacf.ttl", out / "index.html", title)


def tagged_versions() -> list[str]:
    """Versions of the git tags v<x.y.z>; empty (with a note) outside a git repository."""
    try:
        tags = subprocess.run(["git", "tag", "--list", "v*"], cwd=REPO, capture_output=True,
                              text=True, check=True).stdout.split()
    except (OSError, subprocess.CalledProcessError) as exc:
        print(f"no git tags available ({exc}); building latest only")
        return []
    return sorted((m.group(1) for t in tags if (m := TAG.match(t))),
                  key=lambda v: tuple(map(int, v.split("."))))


def export_ontology(tag: str, into: Path) -> Path:
    data = subprocess.run(["git", "archive", "--format=tar", tag, "ontology"], cwd=REPO,
                          capture_output=True, check=True).stdout
    with tarfile.open(fileobj=BytesIO(data)) as tar:
        try:
            tar.extractall(into, filter="data")
        except TypeError:  # Python without extraction filters; archive comes from our own repo
            tar.extractall(into)
    return into / "ontology"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", type=Path, default=REPO / "_site")
    args = ap.parse_args(argv)
    out: Path = args.out
    shutil.rmtree(out, ignore_errors=True)

    build_version(REPO / "ontology", out, "BACF (latest)")
    versions = tagged_versions()
    for version in versions:
        with tempfile.TemporaryDirectory() as tmp:
            build_version(export_ontology(f"v{version}", Path(tmp)), out / version, f"BACF {version}")

    items = "".join(f"<li><a href='{v}/'>{v}</a></li>" for v in reversed(versions)) or "<li>none yet</li>"
    (out / "versions.html").write_text(
        f"<!doctype html><meta charset='utf-8'><title>BACF versions</title><h1>BACF versions</h1>"
        f"<ul><li><a href='./'>latest</a></li>{items}</ul>", encoding="utf-8")
    (out / "404.html").write_text(
        "<!doctype html><meta charset='utf-8'><title>Not found</title><h1>Not found</h1>"
        "<p><a href='/BACF/'>BACF documentation</a></p>", encoding="utf-8")
    (out / ".nojekyll").touch()
    print(f"site: latest + {len(versions)} version(s) -> {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
