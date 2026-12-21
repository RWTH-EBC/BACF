# BACF – developer guide

Orientation for people and agents. Read first; update after changes to structure, classes, commands or
conventions. Concept: `docs/concept.md`; decisions: `docs/decisions/`.

## 1. Purpose

BACF (Building Automation Control Functions) is a lightweight, standard-neutral OWL / SHACL ontology of
control functions (PID, schedules, curves, logic, timers, …), published at `https://w3id.org/bacf#`.
Functions read and write **signals** (datapoints, outputs of other functions) and constants. Successor
of VDI3814ont (`C:\Local-AI\Projects\VDI3814ont`), whose classes, Python runtime and IEC 61131-3
generator are ported step by step.

State (2026-12-21): skeleton. Ontology core + PID + Schedule, example, publish pipeline. Python package
and PLC library not started.

## 2. Layout

| Path | Content |
|---|---|
| `ontology/index.ttl` | Main header (`<https://w3id.org/bacf>`): metadata, version, `owl:imports` of all modules |
| `ontology/core.ttl` | `Function`, `Signal`, `input` / `parameter` / `output`, `release`, limits, value shapes (`RealSource` …), core shapes |
| `ontology/functions/` | One module per category: `control.ttl` (PID), `time.ttl` (Schedule, TimeSlot). Planned: logic, math, signal, sequence |
| `ontology/extensions/plc.ttl` | Opt-in: `PLCReference` (IEC 61131-3 variable / address) |
| `ontology/alignments/brick.ttl` | `brick:Point ⊑ bacf:Signal`. Planned: s223, vdi3814, cdl |
| `examples/` | Instance graphs; all must conform (checked in CI). Planned: `invalid/` for negative cases |
| `vectors/<Class>/*.json` | Planned: language-neutral test vectors (conformance for Python and ST) |
| `python/` | Planned: package `bacf` (`src/bacf/`), tests. Skeleton only |
| `plc/` | Planned: `bacf_lib.st`, generated code |
| `docs/` | `concept.md`, `decisions/NNNN-*.md` (short ADRs) |
| `publish/` | `build_bundle.py` (modules → `build/bacf.{ttl,jsonld,owl,nt}`, `--check` SHACL on examples), `build_site.py` (→ `_site/`), `w3id/` (`.htaccess` + README for the perma-id PR) |
| `.github/workflows/pages.yml` | Build, check, deploy to GitHub Pages (main, tags `v*`; PRs build only) |
| `tools/sandbox_env.sh` | Agent sandbox only: deps into git-ignored `.sandbox/`, prints `ready` |

Generated, git-ignored: `build/`, `_site/`.

## 3. Commands

```bash
pip install rdflib pyshifty pylode                 # local setup (humans)
source tools/sandbox_env.sh                        # agent sandbox instead (ask before installing / testing)
python publish/build_bundle.py --check             # bundle + SHACL check of examples/
python publish/build_site.py --out _site           # site; tagged versions only inside a git repo,
                                                   # pyLODE HTML only with Python >= 3.11 (CI: 3.12)
```

Release: set `owl:versionInfo` + `owl:versionIRI` in `ontology/index.ttl`, CHANGELOG entry,
`git tag v<x.y.z>` and push → workflow deploys `/<x.y.z>/`.

## 4. Conventions

- **One namespace** `bacf:`; modules by category, not by standard. Each module is an `owl:Ontology`
  `<https://w3id.org/bacf/<path>>` importing core; register new modules in `index.ttl` (and the module
  regex in `publish/w3id/.htaccess` if a new top-level folder is added).
- **Class = shape:** a function class is `owl:Class, sh:NodeShape`, `rdfs:subClassOf bacf:Function`;
  each `sh:property` is one port (role, cardinality, `sh:node bacf:RealSource|BooleanSource|IntegerSource`,
  `sh:defaultValue`). Outputs: `sh:nodeKind sh:IRI`.
- **Roles** are `rdf:Property`, subproperties of `bacf:input`, `bacf:parameter` (⊑ input) or `bacf:output`.
- **Inputs** take a signal (IRI), a literal (unit of the related signal) or a `qudt:QuantityValue`.
  Outputs are signals; a signal has one writer.
- **Metadata per class:** `rdfs:label`@en, `rdfs:comment`@en, `dcterms:source` (standard + year).
- **SPARQL constraints:** full IRIs, no `sh:prefixes` (modules must load on their own).
- **No external ontology needed for validation:** no `sh:class` on terms of other ontologies (Brick,
  OWL-Time, …) unless the instance data states the type itself; use `sh:in` lists or `sh:nodeKind`.
- Every leaf function class gets an example, test vectors and (later) a Python block.

## 5. Publishing

Repo: https://github.com/RWTH-EBC/BACF · Pages: https://rwth-ebc.github.io/BACF/ (source: **GitHub
Actions**). Site layout and w3id redirects: `publish/build_site.py`, `publish/w3id/`. Submit the w3id PR
only after the Pages URLs respond (`publish/w3id/README.md`).

## 6. Open points

See `docs/concept.md` §3 (data types, units of literals, indexing, multiple outputs, state / loops,
release behaviour, time, implementations, composites) and §5 (Python design).

## 7. Change log

| Date | Change |
|---|---|
| 2026-12-21 | Fix (first CI run failed): `TimeSlot` `onDay` checked with `sh:in` (7 OWL-Time days) instead of `sh:class time:DayOfWeek`, which needed OWL-Time loaded. New convention: validation needs no external ontology. |
| 2026-12-21 | Repo RWTH-EBC/BACF: placeholders in `publish/w3id/`, `CITATION.cff`, 404 page filled with `https://rwth-ebc.github.io/BACF/`. |
| 2026-12-21 | `build_site.py` runs outside a git repo (latest only) and on Python without tar filters; bundle files written as UTF-8 (no N-Triples warning). |
| 2026-12-21 | Project created from the VDI3814ont redesign: concept, ADRs 0001–0005, core / control (PID) / time (Schedule) / plc / brick modules, example, publish pipeline, Pages workflow, w3id draft. Not yet run or tested. |
