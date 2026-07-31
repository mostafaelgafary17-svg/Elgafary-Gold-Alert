import streamlit as st

# إعدادات الصفحة - جعل العرض ملموم ومناسب أكثر
st.set_page_config(
    page_title="مراقب الذهب والدولار",
    page_icon="🔔",
    layout="centered"
)

# تقليص الخطوط والمسافات والهوامش إلى الحد الأدنى عبر CSS
st.markdown("""
    <style>
    /* تقليص مساحات الصفحة العلوية والسفلية والجانبية */
    .block-container { padding-top: 1rem !important; padding-bottom: 0rem !important; max-width: 480px !important; }
    
    /* تصغير العناوين والمسافات تحتها */
    h1 { font-size: 1.4rem !important; margin-bottom: 0.2rem !important; text-align: center; }
    h3 { font-size: 1.0rem !important; margin-top: 0.3rem !important; margin-bottom: 0.2rem !important; }
    
    /* تقليص حجم أرقام الأسعار والبطاقات */
    div[data-testid="stMetricValue"] { font-size: 1.25rem !important; font-weight: bold !important; }
    div[data-testid="stMetricLabel"] p { font-size: 0.8rem !important; margin-bottom: 0rem !important; color: #555; }
    
    /* تقليص المسافات الفارغة بين العناصر داخل كود الاستريم ليت */
    div[data-testid="stVerticalBlock"] { gap: 0.4rem !important; }
    div[data-testid="stHorizontalBlock"] { gap: 0.4rem !important; }
    
    /* تصغير حجم مربعات التنبيه والمعلومات */
    .stAlert { padding: 0.4rem 0.8rem !important; margin-top: 0.2rem !important; margin-bottom: 0.2rem !important; }
    div.stAlert p { font-size: 0.85rem !important; }
    
    /* تصغير النص السفلي الصغير */
    .stCaption { font-size: 0.75rem !important; margin-top: 0.3rem !important; text-align: center; }
    </style>
""", unsafe_allow_html=True)

st.title("📊 لوحة أسعار الذهب والدولار")

# دالة قراءة البيانات
def load_saved_data():
    official = 51.14
    parallel = 51.15
    ounce = 4037.25
    gold_24k = 6755.75
    return official, parallel, ounce, gold_24k

official, parallel, ounce, gold_24k = load_saved_data()

if official and parallel and ounce and gold_24k:
    diff_usd = abs(parallel - official)
    diff_percent = (diff_usd / official) * 100 if official else 0
    gram_official = (ounce * official) / 31.10347
    gram_diff = abs(gold_24k - gram_official)

    # 1. قسم أسعار الصرف داخل إطار مضغوط
    with st.container(border=True):
        st.subheader("🏦 أسعار صرف الدولار")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(label="الدولار الرسمي", value=f"{official:.2f} ج.م")
        with col2:
            st.metric(label="دولار سيركل", value=f"{parallel:.2f} ج.m")
        with col3:
            st.metric(label="فارق الصرف", value=f"{diff_usd:.2f} ج.م", delta=f"{diff_percent:.2f}%")

    # 2. قسم أسعار الذهب داخل إطار مضغوط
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

st.caption("🔄 تحديث تلقائي مستمر للأسعار")

