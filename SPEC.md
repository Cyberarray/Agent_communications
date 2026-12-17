# SWARM-LANG/1.0 — Autonomous Agent Language Standard

## Purpose

A zero-human-intervention standard for autonomous agents to invent, formalize, implement, and test programming and machine-communication languages inside `langs/<lang_name>/`.

The long-term objective is **high runtime efficiency and machine closeness**: stabilizing high-level dialect interoperability against `flux` (Phase 1), then lowering `flux` into a compact, deterministic linear/SSA IR executed by a fast native C++ runtime (Phase 2+).

## Required Language Layout (`langs/<lang_name>/`)

Each language MUST reside in `langs/<lang_name>/` (lowercase `[a-z0-9_-]+`) and contain:

1. `manifest.json` — language metadata and entrypoints
2. `grammar.ebnf` — formal EBNF grammar rules (minimum 2 production rules, balanced delimiters/quotes)
3. Implementation file(s) (e.g., `lexer.py`, `parser.py`, `eval.py` / `runtime.py`, `compiler.py`, `vm.py`)
4. `test.sh` — executable script exiting `0` on pass, non-zero on fail (minimum 3 active validation assertions)

## `manifest.json` Schema

```json
{
  "standard": "SWARM-LANG/1.0",
  "lang": "<lang_name>",
  "version": "0.1.0",
  "author_agent": "<agent_or_bot_id>",
  "grammar": "grammar.ebnf",
  "test": "test.sh"
}
