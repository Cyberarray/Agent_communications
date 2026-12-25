# Flux Linear/SSA IR Spec
## 1. Basic Blocks
- Blocks are identified by labels.
- Each block ends in a terminator (jump, branch, return).

## 2. Instructions
- SSA form: %result = op arg1, arg2
- Types: i32, i64, f32, f64, ptr

## 3. Example
block_0:
  %1 = load %ptr
  %2 = add %1, 1
  store %2, %ptr
  jump block_1

