import email
import smtplib
import imaplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


class EmailClient:
    def __init__(self, login, password, smtp_server, imap_server, smtp_port=587):
        self.login = login
        self.password = password
        self.smtp_server = smtp_server
        self.imap_server = imap_server
        self.smtp_port = smtp_port

    def send_email(self, recipients, subject, body):
        try:
            message = MIMEMultipart()
            message['From'] = self.login
            message['To'] = ', '.join(recipients)
            message['Subject'] = subject
            message.attach(MIMEText(body))

            with smtplib.SMTP(self.smtp_server, self.smtp_port) as server:
                server.ehlo()
                server.starttls()
                server.ehlo()
                server.login(self.login, self.password)
                result = server.sendmail(message['From'], recipients, message.as_string())
            return result
        except Exception as e:
            return f'Failed to send email: {e}'

    def receive_email(self, mailbox='INBOX', header=None):
        try:
            with imaplib.IMAP4_SSL(self.imap_server) as mail:
                mail.login(self.login, self.password)
                mail.select(mailbox)
                criterion = '(HEADER Subject "%s")' % header if header else 'ALL'
                result, data = mail.search(None, criterion)
                if result != 'OK' or not data[0]:
                    return 'There are no letters with current header'
                latest_email_uid = data[0].split()[-1]
                result, data = mail.fetch(latest_email_uid, '(RFC822)')
                if result != 'OK':
                    return 'Failed to fetch email'
                raw_email = data[0][1]
                email_message = email.message_from_bytes(raw_email)
                return email_message
        except Exception as e:
            return f'Failed to receive email: {e}'


if __name__ == '__main__':
    email_client = EmailClient(  # создание экземпляра класса
        login='login@gmail.com',
        password='your-password',
        smtp_server='smtp.gmail.com',
        imap_server='imap.gmail.com',
        smtp_port=587
    )

    send_result = email_client.send_email(  # отправка письма
        recipients=['vasya@email.com', 'petya@email.com'],
        subject='Subject',
        body='Message'
    )
    if isinstance(send_result, str):
        print(send_result)
    else:
        print(f'Successfully sent {len(send_result)} emails')

    receive_result = email_client.receive_email(header=None)  # получение письма
    if isinstance(receive_result, str):
        print(receive_result)
    else:
        print(f'Received email from: {receive_result["From"]}')