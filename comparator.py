class ComparisonResult:
    def __init__(self, official, parallel, gold_24k, ounce, diff_usd, diff_percent, gram_official, gram_circle, gram_diff):
        self.official = official
        self.parallel = parallel
        self.gold_24k = gold_24k
        self.ounce = ounce
        self.diff_usd = diff_usd
        self.diff_percent = diff_percent
        self.gram_official = gram_official
        self.gram_circle = gram_circle
        self.gram_diff = gram_diff

    def to_telegram_message(self) -> str:
        message = (
            "🔔 **تحديث جديد لأسعار الذهب والدولار** 🔔\n\n"
            f"🏦 **الدولار الرسمي:** {self.official:.2f} ج.م\n"
            f"💳 **دولار سيركل:** {self.parallel:.2f} ج.م\n"
            f"📈 **فارق الصرف:** {self.diff_usd:.2f} ج.م ({self.diff_percent:.2f}%)\n\n"
            f"🏆 **الأونصة العالمية:** ${self.ounce:,}\n"
            f"💵 **الجرام عيار 24 بالرسمي:** {self.gram_official:.2f} ج.م\n"
            f"🟡 **الجرام عيار 24 بسيركل:** {self.gram_circle:.2f} ج.م\n"
            f"📊 **فارق سعر الجرام:** {self.gram_diff:.2f} ج.م\n"
        )
        return message


def compare(official, golden, ounce):
    try:
        if not golden or not official or not ounce:
            return None
            
        parallel = golden.get("parallel_dollar")
        gold_24k = golden.get("gold_24k")
        
        if not parallel or not gold_24k:
            return None

        diff_usd = abs(parallel - official)
        local_ounce_official = ounce * official
        gram_official = local_ounce_official / 31.10347
        gram_circle = gold_24k
        gram_diff = abs(gram_circle - gram_official)
        diff_percent = (diff_usd / official) * 100

        result = ComparisonResult(
            official=official,
            parallel=parallel,
            gold_24k=gold_24k,
            ounce=ounce,
            diff_usd=diff_usd,
            diff_percent=diff_percent,
            gram_official=gram_official,
            gram_circle=gram_circle,
            gram_diff=gram_diff
        )
        return result

    except Exception as e:
        print(f"❌ خطأ أثناء إجراء المقارنة في ملف comparator: {e}")
        return None




