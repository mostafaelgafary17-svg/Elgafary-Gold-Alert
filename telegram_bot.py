# telegram_bot.py
import aiohttp
import asyncio
import ssl
from comparator import ComparisonResult
from config import BOT_TOKEN, CHAT_ID


async def send_message(text: str):
    if not BOT_TOKEN or not CHAT_ID:
        print("⚠️ BOT_TOKEN أو CHAT_ID مش متعينين")
        return

    url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": CHAT_ID,
        "text": text,
        "parse_mode": "Markdown"
    }

    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE

    try:
        async with aiohttp.ClientSession() as session:
            async with session.post(url, json=payload, timeout=15, ssl=ssl_context) as resp:
                if resp.status == 200:
                    print("✅ تم إرسال الرسالة بنجاح")
                else:
                    error_text = await resp.text()
                    print(f"❌ فشل الإرسال: {resp.status} - {error_text}")
    except Exception as e:
        print(f"❌ Error: {e}")


async def send_comparison(result: ComparisonResult):
    msg = result.to_telegram_message()
    await send_message(msg)