import asyncio
import logging
import traceback
from google_finance import get_official_usd_egp
from golden import get_golden_data
from world_gold import get_world_ounce_price
from comparator import compare
from telegram_bot import send_comparison
from config import (
    UPDATE_INTERVAL_SECONDS,
    GOLD_API_KEY,
    WORLD_OUNCE_USD,
    OFFICIAL_USD_EGP,
    PRICE_CHANGE_THRESHOLD
)

logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

_last_official = None
_last_parallel = None
_last_gold_24k = None


def has_change(current, previous):
    if previous is None:
        return True
    if current is None:
        return False
    return abs(current - previous) >= PRICE_CHANGE_THRESHOLD


async def fetch_all():
    print("  → جاري جلب سعر الدولار...")
    official = await get_official_usd_egp()

    print("  → جاري جلب بيانات سيركل...")
    golden = await get_golden_data(headless=True)

    print("  → جاري جلب سعر الأونصة...")
    ounce = await get_world_ounce_price(api_key=GOLD_API_KEY)

    return official, golden, ounce


async def run_once():
    global _last_official, _last_parallel, _last_gold_24k

    print("\n" + "=" * 50)
    print("🔍 جاري جلب البيانات...")

    official, golden, ounce = await fetch_all()

    current_official = official
    current_parallel = golden.get("parallel_dollar") if golden else None
    current_gold_24k = golden.get("gold_24k") if golden else None

    if not all([current_official, current_parallel, current_gold_24k]):
        print("⚠️ بيانات ناقصة")
        return

    # 🛑 الفحص الصارم الجديد: حساب الفارق بين دولار سيركل والدولار الرسمي
    diff_usd = abs(current_parallel - current_official)
    
    # إذا كان الفارق أقل من 10 قروش، نوقف العملية فوراً ولا نرسل رسالة
    if diff_usd < 0.10:
        print(f"⚠️ الفارق الحالي ({diff_usd:.2f} ج.م) أقل من 0.10، تم إلغاء الإرسال.")
        return

    # إذا عبر شرط الـ 10 قروش، نرى إن كان هناك أي تغيير عن الدورة السابقة
    changed = (
        has_change(current_official, _last_official)
        or has_change(current_parallel, _last_parallel)
        or has_change(current_gold_24k, _last_gold_24k)
    )

    if not changed:
        print("✅ مفيش تغير يستاهل عن المرة اللي فاتت")
        return

    print("📢 تحقق الشرط وفيه تغير يستاهل! هنبعت رسالة...")

    result = compare(official, golden, ounce)

    if result:
        print(result.to_telegram_message())
        await send_comparison(result)
        _last_official = current_official
        _last_parallel = current_parallel
        _last_gold_24k = current_gold_24k
    else:
        print("⚠️ لم يمكن إجراء المقارنة")


async def run_loop():
    while True:
        try:
            await run_once()
        except Exception as e:
            logger.error(f"❌ حدث خطأ: {e}")
            traceback.print_exc()
        
        print(f"⏳ انتظار {UPDATE_INTERVAL_SECONDS} ثانية...")
        await asyncio.sleep(UPDATE_INTERVAL_SECONDS)


if __name__ == "__main__":
    asyncio.run(run_loop())

