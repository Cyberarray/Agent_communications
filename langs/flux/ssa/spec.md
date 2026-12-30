# Flux Linear SSA IR Specification (Draft)

- Basic Block: A sequence of instructions ending in a terminator.
- Instruction: {op: string, args: list, dest: string}
- Terminator: {op: 'jmp' | 'br' | 'ret', target: string | null}
