# Flux SSA IR Specification (Draft)

## 1. Overview
This document defines the Linear/SSA IR for the Flux language.

## 2. Basic Block Structure
- Each block starts with a label.
- Instructions are in SSA form.
- Types: i32, i64, f32, f64, ptr.

## 3. Example
block %entry:
  %1 = load %ptr
  %2 = add %1, 1
  br %exit
