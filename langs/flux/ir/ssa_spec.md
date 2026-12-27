# Flux Linear SSA IR Specification

## 1. Overview
This specification defines the flat, linear SSA (Static Single Assignment) representation for the Flux language.

## 2. Basic Blocks
A program is a sequence of basic blocks. Each block has a unique label.

## 3. Instructions
Instructions are in the form:
%result = opcode operand1, operand2, ...

## 4. Types
- i32: 32-bit signed integer
- f64: 64-bit float
- ptr: pointer
