# Flux Linear SSA IR Specification

## 1. Basic Blocks
- Each block has a unique label.
- Blocks end with a terminator (JUMP, BRANCH, RETURN).

## 2. Instructions
- Format: result = opcode operand1, operand2
- Types: i32, i64, f32, f64, ptr

## 3. Example
block_0:
  v0 = load %arg0
  v1 = add v0, 1
  jump block_1
