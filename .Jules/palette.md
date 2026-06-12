# Palette's Journal - UX & Accessibility Learnings

## 2025-06-11 - [Initial Discovery]
**Learning:** In an empty or skeletal repository, the most impactful micro-UX improvement is establishing a clear, accessible foundation (README and entry point) to guide future developers and users.
**Action:** Always ensure the basic project structure follows semantic and accessible standards from the start.

## 2025-06-12 - [Communicating Disabled States]
**Learning:** A disabled button without context can be frustrating. Pairing it with a visual badge and using `aria-describedby` provides both visual and screen-reader context for *why* the action is unavailable.
**Action:** When using disabled buttons for future features, always provide a clear "Why" (e.g., a "Coming Soon" badge) to manage user expectations.
