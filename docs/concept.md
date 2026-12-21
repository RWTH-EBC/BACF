# BACF concept

Status: draft (2026-12-21). Successor of VDI3814ont, which only covered VDI 3814 by name but already
contained functions from ASHRAE Guideline 36, IEC 61131-3 and generic blocks.

## 1. Goals

- Standard-neutral catalogue of building automation control functions; the source standard is metadata
  (`dcterms:source`), not part of the name or namespace.
- Very flexible wiring: every input can be a **datapoint**, the **output of another function** or a
  **constant value** (with or without unit).
- Functions with any number of inputs, outputs and parameters.
- Interface defined once, as data, and reused by validation, docs, the Python runtime and code generators.
- Lightweight: validation works without loading Brick, 223P or any other point ontology.

## 2. Model

| Term | Meaning |
|---|---|
| `bacf:Function` | A function block. Each concrete class is `owl:Class` **and** `sh:NodeShape` |
| `bacf:Signal` | Anything carrying a runtime value: a datapoint or an internal value. Any IRI used as an input/output value is a signal |
| `bacf:input` | Role property for read values. Specific roles are subproperties (`bacf:setpoint`, …) |
| `bacf:parameter` | Subproperty of `bacf:input`: usually constant, but bindable to a signal |
| `bacf:output` | Role property for written signals (always an IRI) |
| Property shape on a class | One **port definition**: role (`sh:path`), cardinality, value kind (`sh:node bacf:RealSource` …), default (`sh:defaultValue`) |

### Connections

A connection always runs through a signal node. An output writes a signal; inputs read it. So a function
with several outputs is unambiguous: each output role points to its own signal.

```turtle
ex:sched a bacf:Schedule ; bacf:output ex:sched_sp .      # internal signal, no datapoint
ex:pid   a bacf:PID ;
    bacf:setpoint    ex:sched_sp ;                        # output of another function
    bacf:measurement ex:T_room ;                          # datapoint (brick:Point)
    bacf:kp          ex:kp_bms ;                          # parameter from a datapoint
    bacf:ki          0.01 ;                               # constant
    bacf:lowerLimit  [ qudt:numericValue 0.0 ; qudt:hasUnit unit:PERCENT ] ;   # constant with unit
    bacf:output      ex:valve_cmd .
```

Full example: `examples/pid_schedule.ttl`. Rules for reading a port:

| Value | Meaning |
|---|---|
| IRI (signal) | read every step |
| literal | constant, in the unit of the related signal |
| `qudt:QuantityValue` | constant with explicit unit |
| not stated | `sh:defaultValue` of the property shape |

- **Execution order** follows from the signals (writer before readers).
- **Single writer:** a signal has at most one writing function (`bacf:SingleWriterShape`).
- **PLC:** internal signals become local variables; datapoints global / I/O variables.

### Modules

One namespace (`https://w3id.org/bacf#`), source split by function category (not by standard):
`core`, `functions/*`, `extensions/*` (opt-in, e.g. `plc`), `alignments/*`. Published as one bundle.

## 3. Open decisions

Proposals; record each final decision in `docs/decisions/`.

| # | Topic | Proposal |
|---|---|---|
| 1 | Signal typing | Implemented as proposed: any IRI is a signal; `a bacf:Signal` optional |
| 2 | Data types | Port declares Real / Boolean / Integer / Enum (`RealSource`, `BooleanSource`, `IntegerSource`; Enum open). Replaces "binary = 0 / 1" |
| 3 | Units of plain literals | Per port: `bacf:unitFrom <role>` (e.g. limits → `bacf:output`) or a fixed QUDT quantity kind; internal signals may carry `qudt:hasUnit` |
| 4 | Order / indexing | Fixed count → separate roles (`minuend` / `subtrahend`); variable count → index node `[ bacf:index 1 ; bacf:signal ex:s1 ]` |
| 5 | Multiple outputs | Blocks return `{role: value}` (list for indexed roles) |
| 6 | State, loops | `bacf:initialValue`; feedback loops only through a previous-step value, otherwise rejected |
| 7 | Release behaviour | `bacf:inactiveBehaviour` hold / value / off |
| 8 | Time | Seconds internally, QUDT for time parameters, global step or per-function sample time, schedule time zone |
| 9 | Implementations | `bacf:implementedBy` → Python class, ST FB, CDL block, FMU; replaces name lookup and `NOT_AS_SUPERCLASS` |
| 10 | Composites | Reserve `bacf:CompositeFunction` + `bacf:hasPart`; scoped internal signals; not in 0.1 |

Later: signal quality / faults, override priorities (BACnet priority array), German labels (`@de`),
`owl:deprecated` for removed terms, instance templates.

## 4. Positioning (to verify against current releases)

- **ASHRAE 223P** has `s223:Function` with `hasInput` / `hasOutput` to `s223:Property`. Option: align
  `bacf:Function` with it (`alignments/s223.ttl`).
- **CDL / CXF (ASHRAE 231P)**: JSON-LD exchange of CDL blocks, ports and connections. BACF stays a light,
  SHACL-validated, executable catalogue covering VDI 3814 and G36, with mappings to CDL.

## 5. Python implementation (planned)

- Loader: parse files / graphs, RDFS closure (subclasses, subproperties), ports from class shapes incl.
  superclasses → `FunctionSpec(ports: role → Binding(kind=signal|const|quantity, value, unit))`.
- Validation: pyshifty; invalid functions skipped and logged with the SHACL message.
- Signal graph: topological order, loop detection, single writer.
- `SignalStore` protocol (dict, BOPTEST / FMU, later BACnet); internal signals included.
- Block registry by class IRI; units (small table, optional pint); ST generator from the same specs.
- Package `bacf` with the ontology as package data; CLI `bacf validate | run | gen-st | migrate`
  (`migrate` rewrites `vdi3814:` graphs of open223-acd, boptest-knowledge-graphs, impc).
- Language-neutral test vectors in `vectors/` as conformance tests for Python and ST.

## 6. Migration from VDI3814ont

Port class by class; per class: ports as property shapes, `dcterms:source`, Python block, vectors.
Replace `defaultSetpoint`-style twins by constants on the input itself; `ConstantValue` becomes
unnecessary for constants (keep it only if a constant must be a separate, overridable signal).
