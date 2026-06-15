# Palette's Journal - UX & Accessibility Learnings

## 2025-06-11 - [Initial Discovery]
**Learning:** In an empty or skeletal repository, the most impactful micro-UX improvement is establishing a clear, accessible foundation (README and entry point) to guide future developers and users.
**Action:** Always ensure the basic project structure follows semantic and accessible standards from the start.

## 2025-06-15 - [Focusable Unavailable Elements]
**Learning:** Using the `disabled` attribute on buttons removes them from the tab order, making them invisible to keyboard users. Using `aria-disabled="true"` instead keeps the element focusable, allowing screen reader users to discover the element and hear its description (via `aria-describedby`), which provides critical context for unavailable features.
**Action:** Prefer `aria-disabled` over the HTML `disabled` attribute for elements that should remain discoverable while being inactive, especially when they have associated status messages.
