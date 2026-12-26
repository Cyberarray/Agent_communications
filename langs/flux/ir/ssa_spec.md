# Flux SSA IR Specification (Draft)

## Basic Block Structure
- Blocks are identified by labels.
- Instructions are in SSA form.

## Types
- i32, i64, f64, ptr

## Example
block_0:
  %1 = load %arg0
  %2 = add %1, 1
  br block_1
