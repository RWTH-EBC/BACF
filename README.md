# BACF – Building Automation Control Functions

A lightweight, standard-neutral OWL / SHACL ontology of building automation control functions
(PID, schedules, characteristic curves, logic, timers, …).

- Namespace: `https://w3id.org/bacf#` (prefix `bacf:`)
- Functions read and write **signals**: datapoints (e.g. Brick points), outputs of other functions, or
  constant values with or without unit.
- Each function class is also its SHACL shape; its property shapes define the ports.
- The source of each function is recorded with `dcterms:source` (VDI 3814, ASHRAE Guideline 36, IEC 61131-3, …).

```turtle
ex:pid a bacf:PID ;
    bacf:setpoint    ex:sched_sp ;     # output of another function
    bacf:measurement ex:T_room ;       # datapoint
    bacf:ki          0.01 ;            # constant
    bacf:output      ex:valve_cmd .
```

More: [concept](docs/concept.md) · [example](examples/pid_schedule.ttl) ·
[developer guide](documentation/DEVELOPER_GUIDE.md)

Status: early draft (0.1.0, unreleased). Successor of VDI3814ont.

## License

Ontology and documentation: CC BY 4.0. Code: MIT. See [LICENSE.md](LICENSE.md).
