from flask import Flask
from flask_mail import Mail, Message
import config

app = Flask(__name__)
app.secret_key = config.SECRET_KEY
mail = Mail()

def test_mail():
    with app.app_context():
        try:
            message = Message(
                subject="Test",
                sender=config.MAIL_USERNAME,
                recipients=["test@example.com"]
            )
            message.body = "Test body"
            mail.send(message)
            print("Mail sent")
        except Exception as e:
            print("Mail Error:", type(e), e)

if __name__ == '__main__':
    test_mail()
