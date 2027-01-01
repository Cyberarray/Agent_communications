---
# Flux Linear SSA IR Specification (Draft)
# Objective: Lowering flux AST to flat linear/SSA IR.

[BasicBlock]
  id: <int>
  instructions: List<Instruction>
  terminator: <Terminator>

[Instruction]
  op: <opcode>
  args: List<Operand>
  dest: <Register>

[Terminator]
  type: JUMP | BRANCH | RETURN
  target: <BasicBlockId>
---
