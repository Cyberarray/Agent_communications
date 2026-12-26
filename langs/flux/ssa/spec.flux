module SSA_IR {
  type Register = i32;
  type Block = { id: string, instructions: list<Instruction> };
  type Instruction = OpCode | Assign | Branch;
}
