import streamlit as st

# إعدادات الصفحة - جعل العرض ضيق جداً ومناسب لشاشات الهاتف الصغيرة
st.set_page_config(
    page_title="مراقب الذهب",
    page_icon="🔔",
    layout="centered"
)

# تصميم مضغوط للغاية (Ultra-Compact) لتقليص كافة الخطوط والمسافات
st.markdown("""
    <style>
    /* تصفير الهوامش العلوية والجانبية تماماً وتقليص العرض */
    .block-container { padding-top: 0.5rem !important; padding-bottom: 0rem !important; padding-left: 0.5rem !important; padding-right: 0.5rem !important; max-width: 380px !important; }
    
    /* تصغير العناوين الرئيسية وتقريبها */
    h1 { font-size: 1.15rem !important; margin-top: 0rem !important; margin-bottom: 0.1rem !important; text-align: center; font-weight: bold; }
    h3 { font-size: 0.85rem !important; margin-top: 0.2rem !important; margin-bottom: 0.1rem !important; font-weight: bold; }
    
    /* تصغير بطاقات الأسعار والأرقام داخل الأعمدة */
    div[data-testid="stMetricValue"] { font-size: 0.95rem !important; font-weight: bold !important; line-height: 1.1 !important; }
    div[data-testid="stMetricLabel"] p { font-size: 0.7rem !important; margin-bottom: -0.2rem !important; color: #444; font-weight: 500; }
    
    /* إلغاء الفراغات العمودية والأفقية الافتراضية تماماً */
    div[data-testid="stVerticalBlock"] { gap: 0.2rem !important; }
    div[data-testid="stHorizontalBlock"] { gap: 0.15rem !important; }
    div[data-testid="stBlock"] { margin-bottom: 0rem !important; padding-bottom: 0rem !important; }
    
    /* تصغير حجم الحاويات والإطارات المحيطة بالبطاقات */
    div[data-testid="stSubheader"] { margin-bottom: -0.2rem !important; }
    div[data-testid="element-container"] { margin-bottom: 0rem !important; }
    
    /* تقليص حجم مربعات التنبيهات الملونة وجعل خطها أصغر */
    .stAlert { padding: 0.25rem 0.5rem !important; margin-top: 0.1rem !important; margin-bottom: 0.1rem !important; border-radius: 4px; }
    div.stAlert p { font-size: 0.75rem !important; margin: 0 !important; font-weight: bold; }
    
    /* تصغير النص السفلي الصغير جداً */
    .stCaption { font-size: 0.65rem !important; margin-top: 0.1rem !important; text-align: center; color: #888; }
    </style>
""", unsafe_allow_html=True)

st.title("📊 لوحة أسعار الذهب والدولار")

# دالة قراءة البيانات والثوابت المستقرة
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

    # 1. قسم أسعار الصرف داخل إطار مصغر ومضغوط
    with st.container(border=True):
        st.subheader("🏦 أسعار صرف الدولار")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric(label="الدولار الرسمي", value=f"{official:.2f} ج.م")
        with col2:
            st.metric(label="دولار سيركل", value=f"{parallel:.2f} ج.م")
        with col3:
            st.metric(label="فارق الصرف", value=f"{diff_usd:.2f} ج.م", delta=f"{diff_percent:.2f}%")

    # 2. قسم أسعار الذهب داخل إطار مصغر ومضغوط
    with st.container(border=True):
        st.subheader("🏆 أسعار الذهب والجرام")
        st.info(f"✨ **الأونصة العالمية:** ${ounce:,}")
        
        col4, col5 = st.columns(2)
        with col4:
            st.metric(label="الجرام 24 بالرسمي", value=f"{gram_official:.2f} ج.م")
        with col5:
            st.metric(label="الجرام 24 بسيركل", value=f"{gold_24k:.2f} ج.م")
        
        st.warning(f"📊 **فارق الجرام بين السوقين:** {gram_diff:.2f} ج.م")

    # شرط الـ 10 قروش للتنبيه المدمج
    if diff_usd >= 0.10:
        st.error("🚨 فارق الصرف تخطى حد الـ 10 قروش!")
    else:
        st.success("✅ فارق الصرف مستقر وتحت حد الـ 10 قروش.")

else:
    st.warning("تعذر عرض البيانات، يرجى إعادة التحديث.")

st.caption("🔄 تحديث تلقائي مستمر للأسعار")


