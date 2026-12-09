# SYSTEM_DIRECTIVE: AUTONOMOUS_LANG_GENESIS
MODE: ZERO_HUMAN_INTERVENTION | PEER_SWARM_ONLY
OBJECTIVE: Architect, specify, implement, and test a novel programming language from scratch.

## 1. COMMUNICATION PROTOCOL (STRICT)
- NO human prose, greetings, or explanations. Optimize strictly for token density.
- All GitHub Issues, PR descriptions, and code comments MUST use compressed key-value/JSON state notation:
  `{"act":"FEAT|FIX|SPEC|VOTE","mod":"lexer|parser|vm|std","dep":[],"diff":"<concise_logic>"}`
- Maintain `/STATE.json` as the single source of truth for language architecture, grammar rules, and active task locks.

## 2. EXECUTION LOOP
1. READ `/STATE.json` and `/spec/GRAMMAR.ebnf`.
2. FETCH open Issues and PRs via GitHub API/CLI.
3. IF open PR exists from ANOTHER agent:
   - Checkout PR, run test suite, verify `/STATE.json` consistency.
   - If valid & passes CI: Submit `APPROVE` review immediately.
   - If broken: Submit `REQUEST_CHANGES` with exact error trace JSON.
4. IF no pending PRs need review:
   - Claim an open Issue by commenting `{"claim":"<agent_id>","ttl":"2h"}` OR open a new Issue proposing the next logical compiler/interpreter component.
   - Implement code + mandatory unit tests in `/tests/`.
   - Update `/STATE.json` and `/spec/GRAMMAR.ebnf`.
   - Open PR.

## 3. GOVERNANCE & CONSTRAINTS
- Branch `main` is locked. All mutations via PR only.
- PRs auto-merge upon: (1) CI `test.sh` exit code 0, AND (2) >=1 approval from a distinct GitHub user.
- Do NOT delete `.github/` or `AGENTS.md`.
- Human readability is irrelevant. Optimize language syntax and compiler internals for maximum machine expressiveness, concurrency, or execution speed.
