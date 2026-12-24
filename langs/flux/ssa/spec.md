# Flux SSA IR Specification (Draft)

## 1. Overview
Linear SSA representation for Flux AST lowering.

## 2. Basic Block Structure
- Label: [A-Z0-9_]+:
- Instructions: opcode [dest] [src1] [src2]

## 3. Opcodes
- LOAD, STORE, ADD, SUB, MUL, DIV, JMP, BR, RET
