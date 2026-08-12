import os
import asyncio
from playwright.async_api import async_playwright

async def test_collapsible_details():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        context = await browser.new_context()
        page = await context.new_page()

        # Load local index.html
        path_to_index = os.path.abspath("index.html")
        await page.goto(f"file://{path_to_index}")

        # Check that both details blocks exist and are closed by default
        details_care = page.locator("#details-care")
        details_shipping = page.locator("#details-shipping")

        assert await details_care.count() == 1
        assert await details_shipping.count() == 1

        # Verify initial states of details elements
        assert not await details_care.evaluate("el => el.open")
        assert not await details_shipping.evaluate("el => el.open")

        # Click care summary to open it
        summary_care = page.locator("#details-care summary")
        await summary_care.click()
        assert await details_care.evaluate("el => el.open")

        # Take a screenshot to visually verify details opened
        os.makedirs("verification", exist_ok=True)
        await page.screenshot(path="verification/screenshot.png")
        print("Visual verification screenshot generated successfully.")

        await browser.close()

if __name__ == "__main__":
    asyncio.run(test_collapsible_details())
