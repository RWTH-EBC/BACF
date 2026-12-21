# 0003 Parameters are inputs

Date: 2026-12-21 · Status: accepted

**Decision.** `bacf:parameter rdfs:subPropertyOf bacf:input`. A parameter is an input that is usually
constant; like any input it can be bound to a signal (live tuning) or a quantity value (explicit unit).

**Consequences.** One set of value rules for all ports. "Point or constant" twins of VDI3814ont
(`setpoint` / `defaultSetpoint`) are no longer needed.
