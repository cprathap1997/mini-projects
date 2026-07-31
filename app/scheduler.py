from apscheduler.schedulers.background import BackgroundScheduler
from datetime import date
import logging

from app import db
from app.models import Friend
from app.mail_service import send_birthday_email  # ✅ import properly

# Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

scheduler = BackgroundScheduler()


def check_birthdays(app):  # ✅ accept app as parameter
    with app.app_context():  # ✅ use existing app
        try:
            today = date.today()

            logger.info("Checking birthdays for: %s", today)

            friends = Friend.query.filter(
                db.extract('month', Friend.birthday) == today.month,
                db.extract('day', Friend.birthday) == today.day
            ).all()

            if friends:
                logger.info("-------------------------------------")

                for f in friends:
                    logger.info("Birthday found: %s", f.name)
                    logger.info("Sending email...")

                    success = send_birthday_email(f)

                    if success:
                        logger.info("Email sent successfully.")
                    else:
                        logger.error("Email failed.")

                    logger.info("-------------------------------------")

            else:
                logger.info("No birthdays today.")

            return friends

        except Exception as e:
            logger.error("Error: %s", str(e))
            return []


def start_scheduler(app):  # ✅ accept app here too
    if not scheduler.running:
        scheduler.add_job(
            func=lambda: check_birthdays(app),  # ✅ pass app
            trigger="interval",
            minutes=1,
            id="birthday_job",
            replace_existing=True
        )

        scheduler.start()
        logger.info("Scheduler started (DEV mode - every 1 min)")