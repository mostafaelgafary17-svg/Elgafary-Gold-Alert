import streamlit as st

# إعدادات الصفحة - جعل العرض عريضاً ليسمح بوجود لوحتين بجانب بعضهما
st.set_page_config(
    page_title="مراقب الذهب والأسعار",
    page_icon="🔔",
    layout="wide"  # تم تغييرها لـ wide لتوسيع مساحة العرض الأفقي
)

# تصميم مضغوط للغاية وتنسيق الأعمدة لتقليص المسافات والخطوط تماماً
st.markdown("""
    <style>
    /* تقليص مساحات الصفحة العلوية والجانبية وتوسيع المساحة العرضية */
    .block-container { padding-top: 0.5rem !important; padding-bottom: 0rem !important; padding-left: 1rem !important; padding-right: 1rem !important; max-width: 900px !important; margin: 0 auto !important; }
    
    /* تصغير العناوين الرئيسية */
    h1 { font-size: 1.25rem !important; margin-top: 0rem !important; margin-bottom: 0.3rem !important; text-align: center; font-weight: bold; }
    h3 { font-size: 0.85rem !important; margin-top: 0.1rem !important; margin-bottom: 0.1rem !important; font-weight: bold; }
    
    /* تصغير بطاقات الأسعار والأرقام لتناسب العرض الجانبي */
    div[data-testid="stMetricValue"] { font-size: 0.9rem !important; font-weight: bold !important; line-height: 1.0 !important; }
    div[data-testid="stMetricLabel"] p { font-size: 0.7rem !important; margin-bottom: -0.3rem !important; color: #444; font-weight: 500; }
    
    /* إلغاء الفراغات تماماً وتقريب العناصر */
    div[data-testid="stVerticalBlock"] { gap: 0.2rem !important; }
    div[data-testid="stHorizontalBlock"] { gap: 0.3rem !important; }
    
    /* تصغير حجم مربعات التنبيهات الملونة */
    .stAlert { padding: 0.25rem 0.5rem !important; margin-top: 0.1rem !important; margin-bottom: 0.1rem !important; border-radius: 4px; }
    div.stAlert p { font-size: 0.75rem !important; margin: 0 !important; font-weight: bold; }
    
    /* تصغير النص السفلي الصغير جداً */
    .stCaption { font-size: 0.65rem !important; margin-top: 0.2rem !important; text-align: center; color: #888; }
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

    # 🛠️ الفكرة البرمجية الجديدة: تقسيم الصفحة إلى عمودين رئيسيين (بجانب بعضهما)
    main_col1, main_col2 = st.columns(2)

    # العمود الأول (على اليمين): أسعار صرف الدولار [1]
    with main_col1:
        with st.container(border=True):
            st.subheader("🏦 أسعار صرف الدولار")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric(label="الدولار الرسمي", value=f"{official:.2f} ج.م")
            with col2:
                st.metric(label="دولار سيركل", value=f"{parallel:.2f} ج.م")
            with col3:
                st.metric(label="فارق الصرف", value=f"{diff_usd:.2f} ج.م", delta=f"{diff_percent:.2f}%")

    # العمود الثاني (على اليسار): أسعار الذهب والجرام [1]
    with main_col2:
        with st.container(border=True):
            st.subheader("🏆 أسعار الذهب والجرام")
            st.info(f"✨ **الأونصة العالمية:** ${ounce:,}")
            
            col4, col5 = st.columns(2)
            with col4:
                st.metric(label="الجرام 24 بالرسمي", value=f"{gram_official:.2f} ج.م")
            with col5:
                st.metric(label="الجرام 24 بسيركل", value=f"{gold_24k:.2f} ج.م")
            
            st.warning(f"📊 **فارق الجرام:** {gram_diff:.2f} ج.م")

    # شريحة التنبيه السفلية لحالة السوق [1]
    if diff_usd >= 0.10:
        st.error("🚨 فارق الصرف تخطى حد الـ 10 قروش!")
    else:
        st.success("✅ فارق الصرف مستقر وتحت حد الـ 10 قروش.")

else:
    st.warning("تعذر عرض البيانات، يرجى إعادة التحديث.")

st.caption("🔄 تحديث تلقائي مستمر للأسعار")



