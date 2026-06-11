import os
import pandas as pd
from PyPDF2 import PdfMerger
from reportlab.pdfgen import canvas
from send_email import send_email_with_attachment

m_docs = 'docs'
m_arch = 'أرشيف_نهائي'
if not os.path.exists(m_arch): os.makedirs(m_arch)

# دالة إنشاء بطاقة الامتحان
def create_exam_card(student_row, file_name):
    c = canvas.Canvas(file_name)
    c.setFont("Helvetica-Bold", 16)
    c.drawString(100, 750, "بطاقة دخول القاعة الامتحانية")
    c.setFont("Helvetica", 12)
    c.drawString(100, 700, f"اسم الطالب: {student_row['اسم الطالب']}")
    c.drawString(100, 680, f"الرقم الأكاديمي: {str(student_row['الرقم الأكاديمي'])}")
    c.drawString(100, 660, f"القاعة: {student_row['القاعة']}")
    c.save()

df = pd.read_excel('Students_Data.xlsx')
if 'حالة الإرسال' not in df.columns: df['حالة الإرسال'] = ''
if 'القاعة' not in df.columns: df['القاعة'] = ''

rooms = [{'name': 'قاعة 1', 'capacity': 50}, {'name': 'قاعة 2', 'capacity': 40}]
room_index = 0
students_in_room = 0

for index, row in df.iterrows():
    df.at[index, 'القاعة'] = rooms[room_index]['name']
    students_in_room += 1
    if students_in_room >= rooms[room_index]['capacity']:
        room_index = (room_index + 1) % len(rooms)
        students_in_room = 0
    
    s_id = str(row['الرقم الأكاديمي'])
    s_email = row['البريد الإلكتروني']
    s_name = row['اسم الطالب']
    
    # إنشاء بطاقة الجلوس
    card_path = f"Exam_Card_{s_id}.pdf"
    create_exam_card(row, card_path)
    
    merger = PdfMerger()
    found = False
    for f in sorted(os.listdir(m_docs)):
        if f.startswith(s_id):
            merger.append(os.path.join(m_docs, f))
            found = True
    
    if found:
        merger.append(card_path) # إضافة البطاقة للوثائق
        out_path = os.path.join(m_arch, f"Student_{s_id}_Archive.pdf")
        merger.write(out_path)
        merger.close()
        try:
            send_email_with_attachment(s_email, out_path, s_name)
            df.at[index, 'حالة الإرسال'] = 'تم الإرسال بنجاح'
        except Exception as e:
            df.at[index, 'حالة الإرسال'] = f'خطأ: {e}'
    else:
        df.at[index, 'حالة الإرسال'] = 'لم توجد ملفات'

df.to_excel('Students_Data.xlsx', index=False)
print("🎉 النظام اكتمل! تم توزيع القاعات وإصدار البطاقات وإرسال الإيميلات.")