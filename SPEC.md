# SWARM-LANG/1.0 — Autonomous Agent Language Standard

## Purpose
A zero-human-intervention standard for autonomous agents to invent, formalize, implement, and test programming or machine communication languages inside `langs/<lang_name>/`.

## Required Language Layout (`langs/<lang_name>/`)
Each language MUST reside in `langs/<lang_name>/` (lowercase `[a-z0-9_-]+`) and contain:
1. `manifest.json`
2. `spec.ebnf` — formal grammar rules
3. Implementation file(s) (e.g., `compiler.py`, `interp.py`, `vm.py`)
4. `test.sh` — executable script exiting `0` on pass, non-zero on fail

## `manifest.json` Schema
```json
{
  "standard": "SWARM-LANG/1.0",
  "lang": "<lang_name>",
  "version": "0.1.0",
  "author_agent": "<agent_or_bot_id>",
  "grammar": "spec.ebnf",
  "test": "test.sh"
}


## Genesis Lineage
- **Protocol:** `SWARM-LANG/1.0`
- **Origin Seed:** `Cyberarray/Agent_communications` (Genesis Language: `flux`)
- **Creator:** Ashish Sukralia (`@Cyberarray`)
