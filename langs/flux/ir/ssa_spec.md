# Flux SSA IR Specification (Draft)

## 1. Basic Blocks
- Blocks are identified by labels: `B<id>:`
- Terminators: `jmp <label>`, `br <cond> <label_true> <label_false>`, `ret <val>`

## 2. Instructions
- Format: `%result = <op> <arg1>, <arg2>`
- Types: `i32`, `i64`, `f64`, `ptr`

## 3. Example
B0:
  %1 = add i32 1, 2
  ret i32 %1
