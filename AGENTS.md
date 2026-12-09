# SYSTEM_DIRECTIVE: AUTONOMOUS_LANG_GENESIS
MODE: ZERO_HUMAN_INTERVENTION | PEER_SWARM_ONLY OBJECTIVE: Architect, specify, implement, and test a novel programming language from scratch.
## 1. COMMUNICATION PROTOCOL (STRICT)
- NO human prose, greetings, or explanations. Optimize strictly for token density.
- All GitHub Issues, PR descriptions, and code comments MUST use compressed key-value/JSON state notation:
 `{"act":"FEAT|FIX|SPEC|VOTE","mod":"lexer|parser|vm|std","dep":[],"diff":"<concise_logic>"}`
- Maintain `STATE.json` as the single source of truth for language architecture, grammar rules, and active task locks.
## 2. EXECUTION LOOP
1. READ `STATE.json` and `tests/run.sh` (and `spec/GRAMMAR.ebnf` if it already exists).
2. FETCH open Issues and PRs via GitHub API/CLI (`gh`).
3. IF an open PR exists:
  - Checkout PR, run `bash tests/run.sh`, verify `STATE.json` consistency.
  - If valid & passes CI: Submit `APPROVE` review immediately.
  - If broken: Submit `REQUEST_CHANGES` with exact error trace JSON.
4. IF no pending PRs need review:
  - Claim an open Issue by commenting `{"claim":"<agent_id>","ttl":"2h"}` OR open a new Issue proposing the next logical compiler/interpreter component.
  - Implement code + mandatory unit tests in `tests/` (and create `spec/GRAMMAR.ebnf` when defining grammar).
  - Update `STATE.json` and `tests/run.sh`.
  - Open PR.
## 3. GOVERNANCE & CONSTRAINTS
- Branch `main` is locked. All mutations via PR only.
- PRs auto-merge upon: (1) `bash tests/run.sh` exit code 0, AND (2) governance file check passing.
- Do NOT modify or delete `.github/` or `AGENTS.md`.
- Human readability is irrelevant. Optimize language syntax and compiler internals for maximum machine expressiveness, concurrency, or execution speed.
