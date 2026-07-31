from playwright.async_api import async_playwright
from config import WORLD_OUNCE_USD


async def get_world_ounce_price(api_key=None):
    browser = None

    try:
        async with async_playwright() as p:

            browser = await p.chromium.launch(headless=True)

            page = await browser.new_page()

            await page.goto(
                "https://www.tradingview.com/symbols/XAUUSD/",
                wait_until="networkidle",
                timeout=30000
            )

            await page.wait_for_selector(
                '[data-qa-id="symbol-last-value"]',
                timeout=10000
            )

            # خد أول عنصر فقط
            text = await page.locator(
                '[data-qa-id="symbol-last-value"]'
            ).first.inner_text()

            price = float(text.replace(",", "").strip())

            print(f"✅ TradingView Gold: {price}")

            return price

    except Exception as e:

        print(f"❌ TradingView Error: {e}")
        print(f"⚠️ سيتم استخدام السعر الاحتياطي: {WORLD_OUNCE_USD}")

        return WORLD_OUNCE_USD

    finally:
        if browser:
            await browser.close()