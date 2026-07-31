import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)

        page = await browser.new_page()

        await page.goto(
            "https://www.google.com/finance/beta/quote/USD-EGP",
            wait_until="networkidle"
        )

        await page.wait_for_timeout(5000)

        print("=" * 80)
        print(await page.locator("body").inner_text())
        print("=" * 80)

        input("اضغط Enter للإغلاق...")

        await browser.close()

asyncio.run(main())