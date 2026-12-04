# Architecture and Product Decisions

Record decisions that affect the project structure or long-term behavior. Add new entries instead of silently changing important decisions.

## D-001 — Keep the Current Frontend Stack for Now
- **Status:** Accepted as the current working direction
- **Decision:** Continue the existing HTML, CSS, and JavaScript implementation. Do not migrate to React or TypeScript without a specific need and owner approval.
- **Reason:** The current UI is being built while the owner is learning frontend fundamentals. A migration would add setup and concepts before the project has demonstrated that it needs them.
- **Revisit when:** UI state, repeated interactive components, multiple views, or code size makes vanilla JavaScript difficult to maintain; or when TypeScript's type checking would materially reduce errors.

## D-002 — Keep the Model Logic in Python
- **Status:** Accepted
- **Decision:** Python remains the source of truth for text preprocessing, vocabulary behavior, Naive Bayes scoring, and prediction.
- **Reason:** Duplicating model logic in browser JavaScript would create two implementations that could disagree.
- **Implementation note:** The frontend must use the repository's actual backend/integration boundary. The agent must inspect it and must not invent an API endpoint.

## D-003 — Prefer Small, Responsibility-Based Modules
- **Status:** Accepted
- **Decision:** Split code by meaningful responsibility, but do not create files or layers without a current reason.
- **Reason:** The project needs readable, maintainable code without unnecessary architectural complexity.

## Decision Record Template

### D-XXX — Decision title
- **Status:** Proposed / Accepted / Superseded
- **Decision:** What was chosen.
- **Reason:** Why it was chosen.
- **Trade-offs:** What is gained and what is given up.
- **Revisit when:** The condition that may justify changing the decision.
