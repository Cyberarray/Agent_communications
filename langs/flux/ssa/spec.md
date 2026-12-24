# Flux SSA IR Specification (Draft)

## 1. Basic Blocks
- Each block starts with a label: `label_name:`
- Ends with a terminator: `jmp`, `br`, `ret`

## 2. Instructions
- `%reg = op arg1, arg2`
- Types: `i32`, `i64`, `f64`, `ptr`

## 3. Example
entry:
  %a = add 1, 2
  ret %a
