import streamlit as st
import google.generativeai as genai
from PIL import Image

# --- إعدادات الصفحة ---
st.set_page_config(page_title="النسر GPT - الاحترافي", page_icon="🦅", layout="wide")

# --- واجهة المستخدم ---
st.title("🦅 النسر GPT")
st.markdown("مرحباً بك! أنا مساعدك الذكي، أستطيع تحليل الصور والإجابة على أسئلتك.")
st.divider()

# --- إعدادات الأمان (القائمة الجانبية) ---
with st.sidebar:
    st.header("⚙️ الإعدادات")
    # يفضل وضع المفتاح هنا أو استخدامه كـ Secret
    api_key = st.text_input("أدخل مفتاح API الخاص بك:", type="password")
    st.info("احصل على مفتاحك من [Google AI Studio](https://aistudio.google.com/)")

# التحقق من وجود المفتاح
if api_key:
    genai.configure(api_key=api_key)
    
    # تنظيم الواجهة في أعمدة
    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("📸 تحليل الصور")
        uploaded_file = st.file_uploader("ارفع صورة (اختياري):", type=["jpg", "jpeg", "png"])
        image = None
        if uploaded_file:
            image = Image.open(uploaded_file)
            st.image(image, caption='الصورة المختارة', use_container_width=True)

    with col2:
        st.subheader("💬 اسأل النسر")
        user_input = st.text_area("ماذا يدور في ذهنك؟", placeholder="اكتب سؤالك هنا...")
        submit_btn = st.button("🚀 إرسال الطلب")

    # --- معالجة الطلب ---
    if submit_btn:
        if user_input or image:
            with st.spinner('⚡ النسر يحلق بحثاً عن الإجابة...'):
                try:
                    # موديل 1.5 Flash هو الأحدث والأسرع للصور والنصوص
                    model = genai.GenerativeModel('gemini-1.5-flash')
                    
                    # بناء قائمة المحتويات (نص + صورة إن وجدت)
                    content_list = []
                    if user_input:
                        content_list.append(user_input)
                    if image:
                        content_list.append(image)
                        if not user_input:
                            content_list.insert(0, "حلل هذه الصورة بالتفصيل.")

                    response = model.generate_content(content_list)
                    
                    st.success("🏁 إجابة النسر:")
                    st.markdown(response.text)
                except Exception as e:
                    st.error(f"❌ حدث خطأ تقني: {e}")
        else:
            st.warning("الرجاء كتابة سؤال أو رفع صورة أولاً.")
else:
    st.warning("👈 يرجى إدخال مفتاح الـ API في القائمة الجانبية لتفعيل النسر.")
