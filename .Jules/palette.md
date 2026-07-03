## 2024-05-15 - [Semantic Heading Accessibility]
**Learning:** Avoid wrapping semantic headings (e.g., `<h1>`) in containers with `role="img"` and `aria-label`. This can cause screen readers to treat the entire block as an image, hiding the heading level and text from the document outline and navigation.
**Action:** Use standard heading tags for branding text and apply `aria-label` only to decorative or non-textual elements that require description.
