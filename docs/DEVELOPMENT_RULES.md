# Development Rules and Code Quality Standards

## 1. General Principles
- Prefer readable, direct code over clever or compressed code.
- Keep the implementation as simple as the requirements allow.
- Optimize for correctness first, then measure performance before optimizing further.
- Follow existing project conventions unless they are clearly harmful.
- Do not introduce abstractions just to appear architecturally sophisticated.

## 2. Function and Method Design
- Each function should have one clear responsibility.
- Keep functions short enough to understand without scrolling through unrelated logic; split them when distinct steps deserve names.
- Avoid god functions that validate input, call the backend, transform data, manipulate the DOM, and handle every error in one block.
- Avoid excessive parameters. Group related data when that improves clarity, not automatically.
- Prefer early returns for invalid or exceptional conditions when they improve readability.
- Avoid deeply nested conditionals; extract meaningful checks or steps.
- Keep side effects visible and localized.

## 3. Code Smells to Avoid
- God functions / god objects.
- Long methods with multiple responsibilities.
- Magic numbers and unexplained string literals.
- Duplicate logic that can drift over time.
- Dead code, unused variables, commented-out code, and unreachable branches.
- Boolean flags that make a function's behavior hard to understand.
- Deep nesting and overly complex conditionals.
- Premature abstraction and unnecessary design patterns.
- Excessive global state and hidden dependencies.
- Broad catch-all error handling that hides failures.
- Mutating shared data unexpectedly.

## 4. Naming and Constants
- Use descriptive names that communicate purpose.
- Use consistent naming conventions across files.
- Replace repeated meaningful literals with named constants or CSS custom properties.
- Do not create constants for values that are obvious and used only once unless naming improves meaning.
- Avoid abbreviations except for widely understood terms.

## 5. HTML
- Use semantic elements (`main`, `nav`, `section`, `form`, `label`, `button`, etc.) appropriately.
- Use buttons for actions and links for navigation.
- Associate labels with inputs.
- Set appropriate input types and autocomplete behavior when relevant.
- Keep heading levels in a logical order.
- Avoid clickable `div` elements when native interactive elements fit.

## 6. CSS
- Keep styles organized by purpose.
- Prefer tokens for repeated design values.
- Avoid inline styles for ordinary presentation.
- Avoid unnecessary specificity, repeated overrides, and routine use of `!important`.
- Include focus, hover, active, and disabled states as appropriate.
- Use responsive units and layout systems where they make the design adapt naturally.
- Do not use fixed heights for text containers when content may wrap.

## 7. JavaScript
- Use `const` by default and `let` when reassignment is required; avoid `var` in new code.
- Prefer explicit, predictable data transformations.
- Handle asynchronous operations and rejected requests deliberately.
- Validate and normalize data at boundaries.
- Do not use `innerHTML` with untrusted user or model text. Prefer `textContent` and safe DOM APIs.
- Avoid attaching duplicate event listeners during repeated initialization.
- Avoid using the DOM as the only source of application state when it creates fragile behavior.
- Keep API/request code separate from presentation code where that separation is useful.

## 8. Errors and User Feedback
- Distinguish invalid input from backend, network, and model failures.
- Show concise, actionable user-facing messages.
- Do not expose stack traces, secrets, internal paths, or sensitive implementation details in the UI.
- Log enough diagnostic information for development without logging unnecessary user message content.
- Never present a failed request as a valid prediction.

## 9. Security and Privacy
- Treat user-submitted messages as untrusted input.
- Do not render untrusted content as HTML.
- Do not put secrets, credentials, or private configuration in frontend source files.
- Do not assume client-side validation is sufficient.
- Avoid collecting or persisting message content unless the product explicitly requires it and the owner understands the privacy implications.

## 10. Testing and Verification
- Test the main user flow after relevant changes.
- Test empty or invalid input and failure responses where applicable.
- Check keyboard operation and visible focus.
- Check responsive layout at relevant viewport widths.
- Run existing project checks; do not invent test commands.
- If no automated test exists, say what was checked manually and what remains unverified.

## 11. Changes and Git Discipline
- Keep each change focused on the requested task.
- Do not reformat or rename unrelated files.
- Inspect `git status` before editing if possible.
- Do not overwrite uncommitted user work.
- When asked to commit, stage only files relevant to the completed task; avoid `git add -A` by default.
- Use commit messages that describe the change, not vague messages such as `update` or `fix stuff`.
