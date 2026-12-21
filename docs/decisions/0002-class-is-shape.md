# 0002 A function class is its own SHACL shape

Date: 2026-12-21 · Status: accepted

**Decision.** Each function class is `owl:Class` and `sh:NodeShape` (implicit class target). Each
property shape is one port definition: `sh:path` (role), `sh:minCount` / `sh:maxCount`, value kind
(`sh:node bacf:RealSource | BooleanSource | IntegerSource`, `sh:nodeKind sh:IRI` for outputs) and
`sh:defaultValue`. The direction follows from the role (subproperty of `bacf:input` / `bacf:output`).

**Consequences.** No separate port vocabulary; validation, docs, Python loader and code generators read
the same definitions. `sh:defaultValue` is used with the meaning "value of an unstated parameter"
(SHACL itself does not apply it).
