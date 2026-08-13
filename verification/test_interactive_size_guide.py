import os
import asyncio
from playwright.async_api import async_playwright

async def test_interactive_size_guide():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context(permissions=['clipboard-read', 'clipboard-write'])
        page = await context.new_page()

        # Load local index.html
        path_to_index = os.path.abspath("index.html")
        await page.goto(f"file://{path_to_index}")

        # Click guide button to open modal
        guide_btn = page.locator("#size-guide-btn")
        await guide_btn.click()

        dialog = page.locator("#size-dialog")
        assert await dialog.is_visible()

        # Check rows exist, are focusable, and have correct roles & labels
        rows = page.locator("#size-dialog tbody tr")
        assert await rows.count() == 4

        # Verify attributes on first row
        row_5 = rows.nth(0)
        assert await row_5.get_attribute("tabindex") == "0"
        assert await row_5.get_attribute("role") == "button"
        assert await row_5.get_attribute("aria-label") == "Select US Size 5 (15.7 mm)"

        # Focus row_5 and press Enter
        await row_5.focus()
        await page.keyboard.press("Enter")

        # Dialog should be closed, focus restored to guide button
        assert not await dialog.is_visible()
        focused_id = await page.evaluate("document.activeElement.id")
        assert focused_id == "size-guide-btn"

        # Selection element value should be US 5, and guide label updated
        size_select = page.locator("#size-select")
        assert await size_select.input_value() == "US 5"

        # Verify toast/status announcement exists
        toast = page.locator("#toast")
        assert await toast.count() == 1

        print("Interactive size guide test passed successfully.")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(test_interactive_size_guide())
