import os
from reportlab.pdfgen import canvas

# إنشاء المجلد باسم إنجليزي بسيط
os.makedirs('docs', exist_ok=True)

def create_sample_pdf(filename, student_name, student_id):
    # الحفظ داخل مجلد 'docs'
    path = os.path.join('docs', filename)
    c = canvas.Canvas(path)
    c.drawString(100, 750, f"Name: {student_name}")
    c.drawString(100, 730, f"ID: {student_id}")
    c.save()

create_sample_pdf('1001_ID.pdf', 'Ibrahim Hashim', '1001')
create_sample_pdf('1001_Cert.pdf', 'Ibrahim Hashim', '1001')

print("✅ تم إنشاء الملفات بنجاح داخل مجلد 'docs'!")