import streamlit as st
import pandas as pd

st.set_page_config(page_title="نظام إدارة الجامعة", page_icon="🎓")

st.title("🎓 نظام الأتمتة الإداري المتكامل")
st.write("ارفع ملف الإكسل وابدأ الأتمتة بضغطة زر")

# رفع الملف
uploaded_file = st.file_uploader("اختر ملف بيانات الطلبة (Excel)", type=['xlsx'])

if uploaded_file is not None:
    df = pd.read_excel(uploaded_file)
    st.write("تم تحميل البيانات بنجاح:")
    st.dataframe(df)
    
    if st.button("🚀 ابدأ المعالجة الآن"):
        with st.spinner("جاري العمل على الملف..."):
            # هنا يمكنك ربط كودك القديم (audit_system.py)
            # سنحاكي النتيجة الآن
            st.success("🎉 تم الإنجاز بنجاح!")
            st.info("النتائج جاهزة في مجلد 'أرشيف_نهائي'")
            
            # خانة النتيجة النهائية
            st.subheader("📊 النتيجة النهائية")
            st.write("تم توزيع الطلاب وإرسال الإيميلات.") 