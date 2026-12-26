# Flux SSA IR Specification (Draft)

## 1. Basic Blocks
- Blocks are identified by labels: `label:`
- Terminators: `jmp`, `br`, `ret`

## 2. Instructions
- Format: `%result = opcode arg1, arg2`
- Types: `i32`, `i64`, `ptr`

## 3. Example
entry:
  %a = add 1, 2
  ret %a
