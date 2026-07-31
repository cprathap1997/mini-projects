from apscheduler.schedulers.background import BackgroundScheduler
from datetime import date
import logging
from flask import current_app
# ✅ Logging setup
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ✅ Scheduler instance
scheduler = BackgroundScheduler()


def check_birthdays():
    from app import create_app, db
    from app.models import Friend
    from app.mail_service import send_birthday_email   # ✅ NEW

    app = create_app()

    with app.app_context():
        try:
            today = date.today()

            logger.info("Checking birthdays...")

            friends = Friend.query.filter(
                db.extract('month', Friend.birthday) == today.month,
                db.extract('day', Friend.birthday) == today.day
            ).all()

            if friends:
                for f in friends:
                    logger.info("Birthday found: %s", f.name)
                    logger.info("Sending email...")

                    try:
                        with current_app.app_context():
                            send_birthday_email(f)

                        logger.info("Email sent successfully.")
                        logger.info("-------------------------------------")

                    except Exception as e:
                        logger.error("SMTP Authentication Failed")
                        logger.error(str(e))
                        logger.info("-------------------------------------")

            else:
                logger.info("No birthdays today.")

            return friends

        except Exception as e:
            logger.error("Error: %s", str(e))
            return []


def start_scheduler():
    if not scheduler.running:
        scheduler.add_job(
            func=check_birthdays,
            trigger="cron",       # ✅ changed from "interval"
            hour=0,
            minute=5,
            id="birthday_job",
            replace_existing=True
        )

        scheduler.start()
        logger.info("Scheduler started (DEV mode - every 1 min)")