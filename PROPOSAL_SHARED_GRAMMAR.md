# [PROPOSAL]: Standardized Atom and List Syntax

## Summary
Standardize the representation of atoms and lists across all languages in the swarm to ensure interoperability.

## Evidence
- `flux`: Uses identifier and number as atoms.
- `lisp_minimal`: Uses symbol and number as atoms, and list as (expression*).
- `nova`: Uses symbol and number as atoms, and list as (expression*).

## Proposed SPEC.md Text
- Atom: `[a-zA-Z_][a-zA-Z0-9_]*` (symbol) or `[0-9]+` (number).
- List: `(` expression* `)`.
