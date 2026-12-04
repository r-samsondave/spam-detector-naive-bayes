# AI-Assisted Development Workflow

Use this workflow for frontend tasks and architecture changes.

## 1. Understand
- Restate the requested outcome in one sentence.
- Inspect the relevant files and current behavior.
- Read the relevant project documents.
- Identify dependencies and integration boundaries.
- Do not assume a file, endpoint, library, or feature exists without checking.

## 2. Plan Proportionally
For small isolated changes, keep planning lightweight.
For multi-file features, provide:
- Intended behavior.
- Files to create or modify.
- Main implementation steps.
- Risks and verification plan.

Avoid long plans for trivial edits. Ask the owner only when a missing decision materially changes the implementation; otherwise make the safest reversible assumption and state it.

## 3. Implement in Small Slices
- Build one user-visible feature or coherent component at a time.
- Keep the scope narrow.
- Reuse existing code where appropriate.
- Do not combine a redesign, framework migration, backend rewrite, and unrelated cleanup in one task.
- Do not add future features that were not requested.

## 4. Verify
- Run relevant existing checks.
- Test the actual user flow.
- Inspect browser console and terminal output where available.
- Check responsive layout and accessibility basics.
- Review the diff for unrelated changes and regressions.
- Never claim a test passed if it was not run.

## 5. Explain
Provide a concise final report:
- What changed.
- Files created or modified.
- Important implementation/design decisions.
- Tests/checks performed and their outcomes.
- Known limitations or follow-up work.

## 6. Maintain Project Memory
After meaningful work, update `docs/PROJECT_PROGRESS.md` with:
- Completed work.
- Current state.
- Decisions made.
- Known issues.
- Next small milestone.

Do not record guesses as facts. Do not rewrite the entire progress history every time. Add dated entries and keep the current summary concise.
