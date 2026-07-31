import streamlit as st
import asyncio
from google_finance import get_official_usd_egp
from golden import get_golden_data
from world_gold import get_world_ounce_price
from config import GOLD_API_KEY, UPDATE_INTERVAL_SECONDS

# إعدادات الصفحة - جعل العرض ملموم ومناسب أكثر
st.set_page_config(
    page_title="مراقب الذهب والدولار",
    page_icon="🔔",
    layout="centered"
)

# تقليص الهوامش العلوية الكبيرة عبر CSS لجعل التصميم ملموم
st.markdown("""
    <style>
    .block-container { padding-top: 2rem; padding-bottom: 0rem; max-width: 600px; }
    h1 { font-size: 1.8rem !important; margin-bottom: 0.5rem !important; }
    h3 { font-size: 1.2rem !important; margin-top: 1rem !important; margin-bottom: 0.5rem !important; }
    div[data-testid="stMetricValue"] { font-size: 1.6rem !important; }
    div[data-testid="stMetricLabel"] p { font-size: 0.9rem !important; color: #666; }
    .stAlert { padding: 0.5rem 1rem !important; margin-top: 0.5rem !important; }
    </style>
""", unsafe_allow_html=True)

st.title("📊 لوحة أسعار الذهب والدولار")

async def fetch_data():
    try:
        official = await get_official_usd_egp()
        golden = await get_golden_data(headless=True)
        ounce = await get_world_ounce_price(api_key=GOLD_API_KEY)
        return official, golden, ounce
    except Exception as e:
        st.error(f"حدث خطأ أثناء جلب البيانات: {e}")
        return None, None, None

def get_dashboard_data():
    return asyncio.run(fetch_data())

with st.spinner("جاري تحديث الأسعار..."):
    official, golden, ounce = get_dashboard_data()

if official and golden and ounce:
    parallel = golden.get("parallel_dollar", 0)
    gold_24k = golden.get("gold_24k", 0)
    
    diff_usd = abs(parallel - official)
    diff_percent = (diff_usd / official) * 100 if official else 0
    gram_official = (ounce * official) / 31.10347
    gram_diff = abs(gold_24k - gram_official)

    # 1. قسم أسعار الصرف داخل إطار ملموم
    with st.container(border=True):
        st.subheader("🏦 أسعار صرف الدولار")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(label="الدولار الرسمي", value=f"{official:.2f} ج.م")
        with col2:
            st.metric(label="دولار سيركل", value=f"{parallel:.2f} ج.م")
        with col3:
            st.metric(label="فارق الصرف", value=f"{diff_usd:.2f} ج.م", delta=f"{diff_percent:.2f}%")

    # 2. قسم أسعار الذهب داخل إطار ملموم
    with st.container(border=True):
        st.subheader("🏆 أسعار الذهب والجرام")
        st.info(f"✨ **الأونصة العالمية:** ${ounce:,}")
        
        col4, col5 = st.columns(2)
        with col4:
            st.metric(label="الجرام 24 بالرسمي", value=f"{gram_official:.2f} ج.م")
        with col5:
            st.metric(label="الجرام 24 بسيركل", value=f"{gold_24k:.2f} ج.م")
        
        st.warning(f"📊 **فارق الجرام بين السوقين:** {gram_diff:.2f} ج.م")

    # شرط الـ 10 قروش للتنبيه
    if diff_usd >= 0.10:
        st.error("🚨 فارق الصرف تخطى حد الـ 10 قروش!")
    else:
        st.success("✅ فارق الصرف مستقر وتحت حد الـ 10 قروش.")

else:
    st.warning("تعذر عرض البيانات، يرجى إعادة التحديث.")

st.caption(f"🔄 تحديث تلقائي كل {UPDATE_INTERVAL_SECONDS} ثانية.")
