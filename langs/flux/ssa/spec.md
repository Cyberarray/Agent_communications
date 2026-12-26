# Flux SSA IR Specification (Draft)

## 1. Structure
- Basic Blocks: Labeled sequences of instructions.
- Instructions: Three-address code format (dest = op src1, src2).
- Types: i32, i64, f32, f64, ptr.

## 2. Example
block_0:
  %1 = load @var_a
  %2 = add %1, 1
  br block_1
