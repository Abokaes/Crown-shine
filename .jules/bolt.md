## 2026-08-20 - Prevent Layout Thrashing in Event Handlers by Replacing innerText with textContent
**Learning:** Reading `.innerText` inside high-frequency input event listeners triggers synchronous layout recalculations (forced reflows) in browser engines because `.innerText` accounts for element styling and visibility. In contrast, `.textContent` returns raw textual content without computing layout styling. Furthermore, querying DOM elements inside an input handler (e.g. `document.getElementById`) forces repeated DOM tree traversals on every single keystroke.
**Action:** Always pre-cache DOM element references outside event handlers and prefer `.textContent` over `.innerText` for text inspection and replacement in fast-path event handlers (like live search or typing inputs).

## 2026-08-22 - Debounce Storage Writes & Avoid Layout Thrashing in Live Textarea Handlers
**Learning:** Calling `localStorage.setItem` synchronously on every character typed inside high-frequency `oninput` handlers blocks the browser's main thread with synchronous storage/disk I/O. Combined with layout-thrashing `.innerText` writes, rapid typing experiences noticeable input latency and frame drops.
**Action:** Use `.textContent` for live character counters and live region updates, and debounce `localStorage.setItem` by 200ms during live input typing to keep the UI thread responsive.

## 2026-08-23 - Prevent Redundant DOM Mutations in Live Input Validation Handlers
**Learning:** Mutating DOM attributes (`setAttribute`, `removeAttribute`), `classList` states (`add`, `remove`), and text nodes (`textContent`) on every single `input` event keystroke triggers unnecessary browser layout recalculations and style invalidation, even when validation state remains identical across consecutive keystrokes.
**Action:** Cache the current state of live validation handlers and only execute DOM modifications when transitioning between distinct validation states (`empty`, `invalid`, `valid`).

## 2026-08-25 - Avoid Repeated innerHTML Parsing in Live Input Handlers
**Learning:** Assigning to `.innerHTML` on every keystroke in live input event listeners (e.g. search empty state feedback) forces the browser HTML parser to destroy, re-parse, and rebuild DOM subtrees repeatedly. Pre-structuring static HTML elements once and updating only specific target text nodes via `.textContent` avoids HTML parsing overhead and style/layout invalidations.
**Action:** Pre-structure static template markup in HTML and mutate only target `.textContent` properties inside high-frequency input handlers.

## 2026-08-26 - Guard DOM Style Writes and Cache Search Target Text in Fast-Path Handlers
**Learning:** Unconditionally setting `.style.display` on DOM elements inside fast-path `input` event listeners forces the browser to re-evaluate element style rules on every single keystroke even when the computed display value does not change. Furthermore, reading `.textContent` repeatedly inside input listeners triggers DOM tree queries on every keystroke.
**Action:** Cache static or slowly-changing target text strings in JavaScript variables, and check `element.style.display !== targetDisplay` before assigning style mutations in fast-path input handlers.
