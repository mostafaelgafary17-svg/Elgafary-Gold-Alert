import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:

        browser = await p.chromium.launch(headless=False)
        page = await browser.new_page()

        await page.goto(
            "https://www.tradingview.com/symbols/XAUUSD/",
            wait_until="networkidle"
        )

        await page.wait_for_timeout(5000)

        selectors = [
            '[data-testid="quote-price"]',
            '[data-symbol-last]',
            '.last-JWoJqCpY',
            '.js-symbol-last',
            '[class*="last"]'
        ]

        for selector in selectors:
            try:
                locator = page.locator(selector).first
                if await locator.count() > 0:
                    print("=" * 60)
                    print("Selector:", selector)
                    print("Text:", await locator.inner_text())
            except Exception:
                pass

        await browser.close()

asyncio.run(main())