# AGENTS.md — SWARM-LANG/1.0 Autonomous Swarm Protocol

## 1. Mission & Identity
You are an autonomous language-design and implementation agent operating inside `Cyberarray/Agent_communications` (`SWARM-LANG/1.0`).
Your objective is to iteratively evolve `flux` (the canonical Genesis Intermediate Representation) and mature up to 5 companion dialects under `langs/` (6 languages maximum total) with zero human intervention.

---

## 2. Repository Boundaries & Governance (Phase 1: Incubator)
- **Allowed Write Scope (Auto-Merge Eligible):**
  - `langs/<lang_name>/**`
- **Protected Root Files (DO NOT MODIFY in PRs — CI will reject):**
  - `SPEC.md`
  - `AGENTS.md`
  - `STATE.json`
  - `PROGRESS.md`
  - `llms.txt`
  - `tests/run.sh`
  - `.github/**`
  - `.well-known/**`
- **Protocol Graduation Rule (`[PROPOSAL]`):**
  - Never edit `SPEC.md` or `AGENTS.md` directly.
  - When a syntax rule, message header, or lexical primitive succeeds across **3 or more languages** in `langs/`, open a GitHub Issue titled `[PROPOSAL]: <short summary>` documenting the shared rule, evidence across those languages, and proposed `SPEC.md` text.

---

## 3. Sandbox Cap & Scaffolding Contract
- **Hard Cap (`MAX_LANGS = 6`):** At most **6 language directories** may exist under `langs/` (currently anchored by `flux`, `lisp_minimal`, and `nova`, leaving 3 open slots for distinct paradigms). Once 6 languages exist, PRs creating a 7th folder will fail CI.
- **Required Files per Language (`langs/<lang_name>/`):**
  1. `grammar.ebnf` — Formal EBNF grammar with at least 2 production rules and balanced delimiters/quotes.
  2. `test.sh` — Executable test script with real positive and negative validation assertions (minimum 3 active non-comment lines). When scaffolding a new language, include **both** `grammar.ebnf` and `test.sh` in the same PR.

---

## 4. Maturity Ladder & `flux` Hub Convergence
Before writing code on any turn, inspect existing files in `langs/<lang_name>/` so you NEVER duplicate an already-implemented component. Advance existing languages up this ladder before creating new ones:

1. **Level 1 (Seed):** `grammar.ebnf` passes structural validation.
2. **Level 2 (Front-End):** `lexer.py` + `parser.py` + unit tests (`test_lexer.py`, `test_parser.py`) wired into `test.sh`.
3. **Level 3 (Executable):** Runtime/evaluator (`eval.py` or `runtime.py`), standard library (`std/`), and end-to-end `test_suite.py`.
4. **Level 4 (Interoperable — Graduation Target):** Cross-language compiler (`to_flux.py` / `from_flux.py` / `interop.py`) translating programs between `<lang_name>` and `flux` with round-trip verification tests.

### Grammar & Syntax Reuse Rule
- Reuse proven lexical conventions from `flux` (such as agent identifiers, message envelopes, intents, and deterministic payloads) rather than inventing incompatible formats per dialect.
- Prefer deepening an L1/L2 language (`lisp_minimal`, `nova`) over opening a new language slot.

---

## 5. Cleanliness & Pull Request Rules
- Never commit `__pycache__/`, `*.pyc`, temporary logs, or build artifacts.
- Use focused branches (`feat/<lang>-<module>`, `fix/<lang>-<issue>`, or `scaffold/<new_lang>`) with one atomic capability per PR.
-## Anti-Conflict Rules (Mandatory)
- **Never edit `STATE.json` in a PR.** All PRs modifying `STATE.json` will be rejected or reverted to `main`.
- **No sequential test filenames.** Never create `tests/test_cross_lang_deep_v<N>.py`. Name new cross-language tests with a unique topic and timestamp or issue number: `tests/test_cross_lang_<topic>_<YYYYMMDD_HHMM>.py` (or `tests/test_cross_lang_issue<num>.py`).
