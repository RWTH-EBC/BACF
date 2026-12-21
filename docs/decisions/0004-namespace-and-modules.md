# 0004 One namespace, modules by function category

Date: 2026-12-21 · Status: accepted

**Decision.** Name BACF (Building Automation Control Functions), namespace `https://w3id.org/bacf#`,
prefix `bacf:`. All terms share the namespace; the source is split into modules by category
(`core`, `functions/*`, `extensions/*`, `alignments/*`), each an `owl:Ontology` importing core and
resolvable at `https://w3id.org/bacf/<module>`. The origin of a class is `dcterms:source`.

**Consequences.** Term IRIs stay stable when a class moves between modules. Users need one prefix.
The published bundle (`bacf.ttl`) contains all modules.

**Rejected.** One namespace per standard (`bacf-vdi:`, `bacf-g36:`): IRIs change when a class is
generalised, more prefixes.
