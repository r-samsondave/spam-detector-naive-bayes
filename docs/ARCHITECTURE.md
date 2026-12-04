# Frontend Architecture Guidelines

## Architecture Goal
Use the simplest architecture that cleanly separates responsibilities and can grow with the project. Favor clear boundaries, small focused files, and predictable data flow. Do not create layers, folders, classes, or abstractions without a present need.

## 1. Current Stack
The current frontend is being built with HTML, CSS, and JavaScript. Keep this stack unless the project owner explicitly approves a migration.

TypeScript and React are possible future choices, not current assumptions:
- TypeScript adds a type system and static checking to JavaScript.
- React is a UI library for building component-based interfaces.
- They can be adopted together, but neither is required for a small, focused UI.

Do not mix a migration with unrelated feature work.

## 2. Separation of Responsibilities
Keep responsibilities distinct:

- **HTML:** semantic page structure and content.
- **CSS:** visual styling, layout, responsive behavior, and interaction states.
- **JavaScript:** UI behavior, form handling, state transitions, and communication with the model/backend boundary.
- **Python/model layer:** text preprocessing, vocabulary/model logic, scoring, and prediction. Do not reimplement this logic in browser JavaScript.

The browser should request a prediction through the project's actual supported integration boundary. Inspect the repository to determine whether this is already an HTTP endpoint, server-rendered flow, or another mechanism. Do not invent an endpoint or assume the browser can import Python modules directly.

## 3. Suggested Organization
Treat this as a possible direction, not a required refactor. First inspect the current `front-end/` contents and preserve working paths and conventions.

A small vanilla frontend may be organized like this:

```text
front-end/
├── index.html
├── pages/                 # only if there are genuinely separate pages
├── assets/
│   ├── images/
│   └── icons/
├── css/
│   ├── base.css           # resets, tokens, typography
│   ├── layout.css         # page and responsive layout
│   └── components.css     # buttons, inputs, result states
└── js/
    ├── app.js             # application startup / orchestration
    ├── ui.js              # DOM rendering and UI state
    └── api.js             # request/response boundary, if applicable
```

Do not create every suggested file automatically. Split files when each has a clear responsibility or the current file is becoming difficult to navigate. For a small page, fewer files are better.

## 4. Data Flow
Keep the data flow easy to follow:

1. User enters a message.
2. UI validates basic input requirements.
3. A focused request function sends the message through the existing backend interface.
4. The backend/model runs the authoritative preprocessing and prediction logic.
5. The frontend handles the response or error.
6. A focused rendering function updates the visible result.

Keep model logic in Python. Keep presentation logic in the frontend. Validate input on the backend as well; frontend validation alone is not a security or correctness boundary.

## 5. State and DOM Management
- Keep UI state minimal and explicit.
- Avoid multiple variables that represent the same fact.
- Avoid reading and writing the same DOM nodes from many unrelated functions.
- Centralize repeated rendering or request behavior only when there is genuine reuse.
- Do not introduce a global state manager for a small application.
- Avoid direct DOM mutation patterns that make state difficult to reason about.

## 6. CSS Architecture
- Prefer design tokens / CSS custom properties for repeated colors, spacing, typography, and radii.
- Use component or page classes with understandable names.
- Avoid overly broad selectors and `!important` as a routine fix.
- Avoid deeply nested selectors and specificity battles.
- Keep responsive rules close to the layout they adapt, or grouped consistently.

## 7. Performance
- Avoid unnecessary dependencies and oversized assets.
- Avoid repeated DOM queries inside tight loops when a reference can be safely reused.
- Avoid expensive layout reads/writes in repeated event handlers.
- Load only what the page needs.
- Prefer simple CSS and browser-native capabilities where adequate.
- Optimize based on observed bottlenecks, not premature micro-optimization.

## 8. Growth and Migration Criteria
Consider React when the UI develops several genuinely reusable interactive components, complex shared state, multiple views, or frequent coordinated updates that are becoming difficult to manage with vanilla JavaScript.

Consider TypeScript when the codebase has enough functions, data structures, and API contracts that explicit types will reduce mistakes and improve refactoring confidence. It can also be introduced incrementally.

Before either migration:
1. Explain the problem the migration solves.
2. Compare the cost and benefit for this repository.
3. Propose a small migration plan.
4. Get the project owner's approval.
5. Migrate one vertical slice and verify it before continuing.

## 9. Architecture Review Questions
- Does each file have one clear reason to change?
- Is the model/backend boundary explicit?
- Is data flow understandable without tracing many files?
- Are abstractions solving current duplication or complexity?
- Can a future maintainer make a small change safely?
- Have we avoided adding infrastructure the project does not need?
