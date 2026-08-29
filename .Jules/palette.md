## 2024-07-10 - [Keyboard Shortcut Hints]
**Learning:** To improve keyboard shortcut discoverability (e.g., '/' for search), a visual <kbd> hint that hides on focus or when input is not empty provides a clean micro-interaction without cluttering the UI during active use.
**Action:** Use `input:focus + kbd, input:not(:placeholder-shown) + kbd { display: none; }` to toggle hint visibility.
