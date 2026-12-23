# Flux Linear SSA IR Specification

## Basic Blocks
- Blocks are identified by labels.
- Each block ends with a terminator (jump, branch, return).

## Instructions
- SSA form: %result = opcode arg1, arg2
- Types: i32, i64, f64, ptr
