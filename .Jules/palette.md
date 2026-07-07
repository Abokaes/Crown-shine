## 2024-05-22 - [Quick Search Shortcut & Discoverability]
**Learning:** Global keyboard shortcuts (like '/' for search) must exclude active input/editable elements to avoid breaking user input. Visual hints (<kbd>) should hide on focus for a clean UI, but only reappear on blur if the input is empty to avoid overlapping text.
**Action:** Always check `document.activeElement` in global listeners and use `blur` logic to manage hint state based on input value.
