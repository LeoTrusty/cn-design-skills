# Accessibility — deep dive

## Focus rules of thumb

- Prefer natural focusable elements.
- `tabindex="0"` to add; `tabindex="-1"` to programmatically focus / remove from tab order.
- Avoid positive tabindex values.

## When ARIA

Use APG patterns for tabs, combobox, menu, feed — and test with a real screen reader.
Incorrect ARIA is worse than none.
