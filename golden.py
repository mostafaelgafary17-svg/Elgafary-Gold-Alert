# golden.py
import asyncio
import re
from playwright.async_api import async_playwright, TimeoutError as PlaywrightTimeout


async def get_golden_data(headless: bool = True):
    browser = None
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=headless)
            context = await browser.new_context(
                user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
            )
            page = await context.new_page()

            await page.goto(
                "https://www.golden-circle.net/en/prices",
                wait_until="networkidle",
                timeout=30000
            )
            await page.wait_for_timeout(4000)

            text = await page.locator("body").inner_text()

            dollar_match = re.search(r"Dollar\s*\(Gold\s*Market\):\s*([\d.]+)", text)
            price_match = re.search(r"24\s*Karat\s*([\d,]+\.\d+)", text)

            if dollar_match and price_match:
                dollar = float(dollar_match.group(1))
                sell24 = float(price_match.group(1).replace(",", ""))
                return {"parallel_dollar": dollar, "gold_24k": sell24}

            return None

    except PlaywrightTimeout:
        print("❌ Timeout: Golden Circle")
        return None
    except Exception as e:
        print(f"❌ Error: {e}")
        return None
    finally:
        if browser:
            await browser.close()