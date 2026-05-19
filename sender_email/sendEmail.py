import smtplib
from email.message import EmailMessage
from string import Template
from pathlib import Path
html = Template(Path('index.html').read_text())
email = EmailMessage()
email['From'] = 'kolade daramola'
email['To'] = 'idrisadeizaabdulrasheed@gmail.com'
email['Subject'] = 'DKANIMOUS24'

email.set_content(html.substitute({'name':'Rasheed'}),'html')

with smtplib.SMTP('smtp.gmail.com', 587) as smtp:
    smtp.ehlo()
    smtp.starttls()
    smtp.login('dkanimous24@gmail.com', 'xmgd bbsl hnjo zxcn')
    smtp.send_message(email)
    print('all good boss!')