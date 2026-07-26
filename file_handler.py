import pdfplumber
import docx
import email
from email import policy
from email.parser import BytesParser

def read_txt(uploaded_file):

    return uploaded_file.read().decode("utf-8")

def read_pdf(uploaded_file):

    text = ""

    with pdfplumber.open(uploaded_file) as pdf:

        for page in pdf.pages:

            if page.extract_text():

                text += page.extract_text()

    return text

def read_docx(uploaded_file):

    document = docx.Document(uploaded_file)

    text = ""

    for para in document.paragraphs:

        text += para.text + "\n"

    return text

from email import policy
from email.parser import BytesParser

def read_eml(uploaded_file):

    msg = BytesParser(policy=policy.default).parse(uploaded_file)

    subject = msg["subject"]
    sender = msg["from"]

    body = ""

    if msg.is_multipart():

        for part in msg.walk():

            if part.get_content_type() == "text/plain":

                body += part.get_content()

    else:

        body = msg.get_content()

    return {
        "subject": subject,
        "sender": sender,
        "body": body
    }