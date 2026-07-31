from apscheduler.schedulers.background import BackgroundScheduler
from datetime import date
import logging

# ✅ Logging setup
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ✅ Scheduler instance
scheduler = BackgroundScheduler()


def check_birthdays():
    from app import create_app, db   # lazy import (avoids circular import)
    from app.models import Friend

    app = create_app()

    with app.app_context():
        try:
            today = date.today()

            logger.info("Checking birthdays for: %s", today)

            friends = Friend.query.filter(
                db.extract('month', Friend.birthday) == today.month,
                db.extract('day', Friend.birthday) == today.day
            ).all()

            if friends:
                logger.info("-------------------------------------")
                logger.info("Today's Birthdays")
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


def start_scheduler():
    if not scheduler.running:
        scheduler.add_job(
            func=check_birthdays,
            trigger="interval",   # DEV mode
            minutes=1,
            id="birthday_job",
            replace_existing=True
        )

        scheduler.start()
        logger.info("Scheduler started (DEV mode - every 1 min)")