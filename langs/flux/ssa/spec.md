# Flux Linear SSA IR Specification

## Basic Block Structure
- Label: Unique identifier
- Instructions: List of SSA instructions
- Terminator: Branch or Return

## Instruction Format
- Opcode: [LOAD, STORE, ADD, SUB, CALL, BRANCH, RETURN]
- Operands: [Reg, Const, Label]
- Destination: Reg
