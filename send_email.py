import smtplib
from email.message import EmailMessage

def send_email_with_attachment(student_email, file_path, student_name):
    # لا تضع أي مسافات داخل علامات التنصيص للإيميل أو كلمة السر
    email_sender = 'abcg74800@gmail.com'
    email_password = 'jnpxrlekmazyhpyo'
    
    msg = EmailMessage()
    msg['Subject'] = 'وثائق الطالب الأكاديمية'
    msg['From'] = email_sender
    msg['To'] = student_email
    
    msg.set_content(f"عزيزي الطالب/ة {student_name}،\n\nتجدون مرفقاً طياً الوثائق الأكاديمية الخاصة بكم.\n\nمع التقدير.")
    
    with open(file_path, 'rb') as f:
        file_data = f.read()
        msg.add_attachment(file_data, maintype='application', subtype='pdf', filename='Student_Archive.pdf')
        
    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as smtp:
        smtp.login(email_sender, email_password)
        smtp.send_message(msg)