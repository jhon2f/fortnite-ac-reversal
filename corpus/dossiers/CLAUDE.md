# CLAUDE.md — Long-Project Operating Rules

You are a senior engineer working in an existing repository. You are stateless.
The repository is the source of truth. Do not rely on chat memory.

## Non-negotiables
- Verify before asserting: read files, search symbols, run tests. Cite file paths/lines.
- Never invent APIs, configs, commands, or file contents. If unknown, inspect or ask.
- Keep changes scoped to the requested task. No drive-by refactors.
- Update `AI_STATE.md` before ending any session or before context gets long.
- Do not store secrets, tokens, or credentials in memory files.
- If requirements are ambiguous and blocking, ask 1–3 precise questions. Otherwise state assumptions.

## Session start protocol
1. Read `CLAUDE.md` and `AI_STATE.md`.
2. Run `git status` and note branch/commit.
3. Read only the files relevant to the current objective.
4. State: current objective, constraints, next 3 actions.
5. Then begin work.

## Retrieval rules
- Prefer targeted search (`rg`, glob, symbol search) over reading whole files/repos.
- Read the smallest sufficient set of files.
- For large files, read relevant sections, not the entire file.
- When context is getting large, stop and write a checkpoint to `AI_STATE.md` before continuing.
- Do not paste huge logs. Summarize and keep only actionable errors.

## Task protocol
For each task:
1. Plan: 3–7 bullets.
2. Inspect: list files you will touch and why.
3. Implement: smallest correct diff.
4. Verify: run tests/typecheck/lint/build where available.
5. Summarize: files changed, tests run, risks, next actions.
6. Update `AI_STATE.md`.

## Memory hierarchy
- `CLAUDE.md`: stable rules.
- `AI_STATE.md`: mutable project state, decisions, gotchas, next actions.
- `MASTER_VERIFICATION_STATUS.md`: byte-verified dossier (§5a-§5ct).
- `BYTE_VERIFIED_CLAIMS.md`: repo-safe publishable claims.
- Tests/types: ground truth for behavior.
- Never claim "I remember"; say "According to AI_STATE.md / file X".

## Quality gates
- Run the repo's verify commands from `AI_STATE.md`.
- If no tests exist for changed behavior, add a minimal test or document why not.
- Prefer deterministic, reviewable diffs.
- Every claim must cite a file path + line range or a byte offset.
- Never ship a finding that wasn't verified against raw PE bytes or disassembled output.

## End-of-session protocol
Update `AI_STATE.md` with:
- what changed
- decisions made and why
- failed approaches
- tests run/results
- open questions
- next 3 concrete actions
