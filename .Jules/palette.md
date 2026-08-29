## 2025-06-22 - [Keyboard Shortcut Discoverability]
**Learning:** To improve keyboard shortcut discoverability (e.g., '/' for search focus), use `aria-keyshortcuts` on the input element and provide a visual `<kbd>` hint that hides on focus to minimize UI clutter.
**Action:** Always pair global shortcuts with visual hints and the `aria-keyshortcuts` attribute, ensuring the listener ignores events when the user is already typing in an input.
