# PLC (IEC 61131-3)

Planned: `bacf_lib.st` (one `FB_<Class>` per function class) and `generated/` (output of the ST
generator in `python/src/bacf/codegen/st/`). Port from VDI3814ont `impl/function_blocks/plc/vdi3814_lib.st`.
Internal signals become local variables, datapoints global or I/O variables (`extensions/plc.ttl`).
