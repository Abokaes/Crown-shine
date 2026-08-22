## 2026-08-20 - Prevent Layout Thrashing in Event Handlers by Replacing innerText with textContent
**Learning:** Reading `.innerText` inside high-frequency input event listeners triggers synchronous layout recalculations (forced reflows) in browser engines because `.innerText` accounts for element styling and visibility. In contrast, `.textContent` returns raw textual content without computing layout styling. Furthermore, querying DOM elements inside an input handler (e.g. `document.getElementById`) forces repeated DOM tree traversals on every single keystroke.
**Action:** Always pre-cache DOM element references outside event handlers and prefer `.textContent` over `.innerText` for text inspection and replacement in fast-path event handlers (like live search or typing inputs).

## 2026-08-22 - Debounce Storage Writes & Avoid Layout Thrashing in Live Textarea Handlers
**Learning:** Calling `localStorage.setItem` synchronously on every character typed inside high-frequency `oninput` handlers blocks the browser's main thread with synchronous storage/disk I/O. Combined with layout-thrashing `.innerText` writes, rapid typing experiences noticeable input latency and frame drops.
**Action:** Use `.textContent` for live character counters and live region updates, and debounce `localStorage.setItem` by 200ms during live input typing to keep the UI thread responsive.
