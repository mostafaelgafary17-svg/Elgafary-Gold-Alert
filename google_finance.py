import re
from playwright.async_api import async_playwright
from config import OFFICIAL_USD_EGP


async def get_official_usd_egp():
    """
    يجلب سعر USD/EGP مباشرة من Google Finance
    """

    url = "https://www.google.com/finance/beta/quote/USD-EGP"

    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=True)

            page = await browser.new_page()

            await page.goto(url, wait_until="networkidle")

            await page.wait_for_timeout(3000)

            text = await page.locator("body").inner_text()

            await browser.close()

        # نبحث عن:
        # United States Dollar / Egyptian Pound
        # 51.1424

        pattern = r"United States Dollar\s*/\s*Egyptian Pound\s+([0-9]+\.[0-9]+)"

        match = re.search(pattern, text)

        if match:
            rate = float(match.group(1))
            print(f"✅ Google Finance USD/EGP: {rate}")
            return rate

        print("❌ لم يتم العثور على سعر الدولار")
        return OFFICIAL_USD_EGP

    except Exception as e:
        print(f"❌ Google Finance Error: {e}")
        return OFFICIAL_USD_EGP