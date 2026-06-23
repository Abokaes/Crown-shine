## 2025-06-23 - [Accessible Copy-to-Clipboard]
**Learning:** Transient UI updates like "Copied!" must be announced to screen readers using `aria-live="polite"` to ensure non-visual users receive the same confirmation as sighted users. Combining this with `aria-label` on the button ensures context is never lost during the interaction.
**Action:** Always pair asynchronous feedback messages with `aria-live` and use `aria-label` for buttons that perform actions where the visible label might be generic or change state.
