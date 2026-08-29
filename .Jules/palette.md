## 2025-06-20 - [Global Shortcut Boundaries]
**Learning:** Global keyboard shortcuts (like '/' for search) must account for `contenteditable` elements in addition to standard `input` and `textarea` tags to avoid disrupting user input in rich-text editors.
**Action:** Always include `!document.activeElement.isContentEditable` in shortcut guard clauses.
