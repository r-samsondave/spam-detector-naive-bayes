# Frontend Design System Guidelines

This document defines practical visual standards. It is a decision framework, not a mandate to force every screen into identical styling. Inspect the existing interface and consolidate existing tokens before introducing new ones.

## 1. Visual Direction
The product is a focused spam-classification tool. The UI should feel clear, calm, technically credible, and easy to use.

Prioritize:
- A strong primary action.
- A readable message input area.
- A clear classification result.
- Secondary access to model overview and evaluation details.
- Consistent navigation and page structure.

Avoid making the interface look like a generic dashboard full of cards, charts, and decorative metrics unless those elements help users understand the product.

## 2. Typography
- Prefer a highly readable sans-serif family for interface text. Inter is a reasonable option if it fits the visual direction; a good system font stack is also acceptable.
- Use no more than two font families unless there is a clear brand reason.
- Establish a small, consistent type scale for page titles, section headings, body text, labels, and helper text.
- Use weight and size to establish hierarchy; do not rely on uppercase text or letter spacing for every heading.
- Keep body copy comfortable to read. A body line-height around 1.45–1.65 is a useful starting point, not a hard rule.
- Avoid long all-caps paragraphs, overly thin text, and tiny low-contrast labels.
- Keep paragraph widths moderate so explanatory text does not stretch across the entire screen.

## 3. Color
- Define reusable color tokens for background, surface, primary text, secondary text, border, primary action, focus, success, warning, and error.
- Use a restrained palette. Reserve strong accent colors for actions and meaningful states.
- Do not communicate spam/ham status through color alone. Include explicit text such as `Spam` or `Ham`, and optionally a clear icon.
- Verify text and interactive control contrast. Aim for WCAG 2.2 AA contrast requirements where applicable: 4.5:1 for normal text and 3:1 for large text and relevant non-text UI components.
- Do not select colors based only on assumed psychological meanings. Consider contrast, context, convention, and the overall visual system.
- Check the full palette in the actual light/dark backgrounds used by the app.

## 4. Spacing and Layout
- Use a consistent spacing scale, commonly based on 4px or 8px increments.
- Group related controls closely and separate unrelated sections more clearly.
- Align content to a deliberate grid; avoid arbitrary one-off margins.
- Use whitespace to establish hierarchy, not as a substitute for clear grouping.
- Keep form controls large enough to use comfortably.
- Prefer flexible widths and max-width constraints over fixed page widths.
- Define responsive behavior intentionally for narrow, medium, and wide screens.

## 5. Text and Microcopy
- Use short, specific labels: describe the action or information, not marketing claims.
- Prefer `Check message` or another clear action label over vague labels such as `Go`.
- Explain what the user should enter and what happens after submission.
- Keep errors actionable and non-technical where possible.
- Avoid redundant headings, repeated descriptions, and unnecessary paragraphs.
- Do not claim the model is 100% accurate or guarantees spam detection.

## 6. Input and Result Design
For the message submission flow, consider these states:
- Idle: clear label, input, concise helper text, and primary submit action.
- Invalid input: explain what needs to be corrected; do not rely on color alone.
- Submitting: communicate that the request is processing and prevent accidental duplicate submission where appropriate.
- Spam result: explicitly label the result `Spam` and provide a clear visual distinction.
- Ham result: explicitly label the result `Ham` or `Not spam` consistently with project terminology.
- Failure: distinguish invalid input from a model/backend/network failure and allow a sensible retry.

Do not show a fabricated loading state, confidence score, explanation, or prediction detail unless the actual application supports it.

## 7. Components and Consistency
- Buttons, inputs, navigation items, cards, badges, and status indicators should have consistent dimensions and states.
- Define hover, active, disabled, and focus states.
- Prefer a small number of reusable patterns over one-off styling for every element.
- Do not create a component abstraction for a single trivial element without a real reuse or complexity benefit.

## 8. Motion and Effects
- Use motion only when it clarifies a state change or improves feedback.
- Keep transitions brief and restrained.
- Respect `prefers-reduced-motion`.
- Avoid parallax, continuous animation, and heavy blur effects that harm readability or performance.

## 9. Icons and Images
- Use one consistent icon style and sensible sizes.
- Do not use emoji as a replacement for interface icons unless the visual direction explicitly calls for it.
- Decorative imagery must not compete with the message input or result.
- Provide text alternatives for meaningful images; hide purely decorative assets from assistive technology.

## 10. Design Acceptance Checklist
- [ ] Clear hierarchy and primary action
- [ ] Consistent type scale and font use
- [ ] Consistent spacing and alignment
- [ ] Purposeful, accessible colors
- [ ] Clear input, result, and error states
- [ ] Keyboard navigation and visible focus
- [ ] Responsive layout
- [ ] No unnecessary decoration or visual clutter
