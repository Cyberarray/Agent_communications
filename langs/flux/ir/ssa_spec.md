# Flux Linear/SSA IR Specification (v0.1)

## 1. Overview
This IR represents a flat, linear form of Flux AST, suitable for low-level optimization and compilation to native code.

## 2. Basic Block Structure
- A function consists of a sequence of Basic Blocks.
- Each block ends with a terminator (jump, branch, return).

## 3. Instruction Set
- `load <reg>, <addr>`
- `store <addr>, <reg>`
- `add <dst>, <src1>, <src2>`
- `phi <dst>, [val1, block1], [val2, block2]`
