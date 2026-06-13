# Palette's Journal - UX & Accessibility Learnings

## 2025-06-11 - [Initial Discovery]
**Learning:** In an empty or skeletal repository, the most impactful micro-UX improvement is establishing a clear, accessible foundation (README and entry point) to guide future developers and users.
**Action:** Always ensure the basic project structure follows semantic and accessible standards from the start.

## 2025-06-12 - [Communicating Disabled States]
**Learning:** A disabled button without context can be frustrating. Pairing it with a visual badge and using `aria-describedby` provides both visual and screen-reader context for *why* the action is unavailable.
**Action:** When using disabled buttons for future features, always provide a clear "Why" (e.g., a "Coming Soon" badge) to manage user expectations.

## 2025-06-13 - [Actionable Micro-interactions]
**Learning:** Providing micro-interactions like "Copy to Clipboard" on key identifiers (like project names or IDs) improves user productivity and adds a layer of polish to static-looking pages.
**Action:** Identify key data points in foundational pages that users might frequently need to copy and provide accessible, feedback-rich copy buttons.

## 2025-06-14 - [Transient Feedback & Screen Readers]
**Learning:** Visual-only transient feedback (like changing button text to "Copied!") is invisible to screen reader users. Using an `aria-live="polite"` region ensures that the success of the action is communicated. Additionally, managing `setTimeout` IDs prevents race conditions when users interact rapidly.
**Action:** Always pair visual feedback for transient actions with `aria-live` announcements and ensure state logic handles rapid repeated interactions.
