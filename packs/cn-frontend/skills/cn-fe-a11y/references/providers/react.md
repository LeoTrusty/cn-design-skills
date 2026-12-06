# cn-fe-a11y — provider: react

- Prefer native `<button>`, `<a href>`, `<label htmlFor>`.
- Dialogs: focus initial element; restore on close; `aria-modal` / inert backdrop.
- Route changes: consider focus to main heading (`tabIndex={-1}` + `.focus()`).
- Testing Library: prefer role/name queries; add jest-axe or equivalent in CI.
