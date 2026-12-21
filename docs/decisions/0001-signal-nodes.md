# 0001 Connections run through signal nodes

Date: 2026-12-21 · Status: accepted

**Context.** Inputs must accept a datapoint, the output of another function or a constant. Pointing an
input at a function is ambiguous when that function has several outputs.

**Decision.** Every output writes a signal (an IRI); inputs read signals, literals or
`qudt:QuantityValue` nodes. Any IRI used as an input or output value counts as a signal, so validation
needs no point ontology; `brick:Point rdfs:subClassOf bacf:Signal` is an optional alignment. Role
properties are `rdf:Property` because their values mix nodes and literals.

**Consequences.** Function-to-function wiring needs an internal signal node (cheap; becomes a local
variable in PLC code). Not OWL-DL clean; validation is done with SHACL. Single-writer rule on signals.

**Rejected.** Addressing an output by (function, role) in a blank node, like CDL `connect(a.y, b.u)`:
verbose, harder to query, and physical points still need a separate mechanism.
