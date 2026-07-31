from flask_mail import Mail, Message
from flask import current_app
import logging

mail = Mail()
logger = logging.getLogger(__name__)


def send_birthday_email(friend):
    try:
        # Create email message
        msg = Message(
            subject="Happy Birthday 🎉",
            recipients=[friend.email]
        )

        # HTML email content
        msg.html = f"""
        <html>
            <body>
                <h2>🎉 Happy Birthday, {friend.name}! 🎂</h2>
                <p>{friend.message}</p>
                <br>
                <p>Wishing you a fantastic year ahead!</p>
            </body>
        </html>
        """

        # Send email
        mail.send(msg)

        logger.info("Email sent successfully to %s", friend.email)

    except Exception as e:
        logger.error("SMTP Error: %s", str(e))
        raise