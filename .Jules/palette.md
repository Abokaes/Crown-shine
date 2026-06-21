## 2025-06-21 - [Accessible Transient Feedback]
**Learning:** Transient UI feedback (such as text changes to 'Copied!' or character counters) must be communicated to screen reader users via an `aria-live` region to ensure the change in state is perceived without interrupting the current task.
**Action:** Always pair visual state changes with an `aria-live` region (e.g., `aria-live="polite"`) to maintain accessibility for screen reader users.
