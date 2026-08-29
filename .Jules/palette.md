## 2026-06-24 - [Keyboard Shortcut Discoverability]
**Learning:** To improve keyboard shortcut discoverability (e.g., '/' for search focus), use `aria-keyshortcuts` on the input element, provide a visual `<kbd>` hint that hides on focus, and use `event.preventDefault()` to prevent the trigger character from being entered into the field.
**Action:** Always pair global keyboard listeners with visual hints and ensure they don't interfere with natural typing in other inputs.
