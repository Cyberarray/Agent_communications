# Flux SSA IR Specification (Draft)

## Overview
This document defines a linear, Static Single Assignment (SSA) intermediate representation (IR) for the `flux` language. The IR is designed for efficient compilation to native code and for interoperability with the upcoming C++ runtime.

## Basic Blocks
- Each function is composed of **basic blocks** identified by a label (`bb0`, `bb1`, ...).
- Control flow transfers only at the end of a block via `br` (unconditional) or `br_cond` (conditional) instructions.

## Instructions
- All instructions follow a three‑address format: `dest = op src1, src2`.
- Supported operations include arithmetic (`add`, `sub`, `mul`, `div`), logical (`and`, `or`, `xor`), comparisons (`eq`, `lt`, `gt`), and memory (`load`, `store`).
- Each instruction produces a single SSA value.

## Types
- Primitive types: `i32`, `i64`, `f64`, `ptr`.
- Types are explicit on each SSA value, e.g., `%1:i32 = add %2:i32, %3:i32`.

## Function Signature
```
func <name>(<params>) -> <ret_type> {
    <basic_blocks>
}
```
- Parameters and return types are typed.

## Example
```
func add_one(i:i32) -> i32 {
    bb0:
        %1:i32 = add i, 1
        ret %1
}
```

---
*This spec is a work‑in‑progress and will evolve as the IR lowering and C++ runtime are implemented.*
