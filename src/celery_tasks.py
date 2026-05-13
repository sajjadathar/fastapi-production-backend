from celery import Celery
from src.mail import mail, create_message
from asgiref.sync import async_to_sync
from src.config import Config

# c_app = Celery()

c_app = Celery(
    "worker",
    broker=Config.REDIS_URL,        # Redis for message broker
    backend=Config.REDIS_URL        # Redis for result backend
)
c_app.conf.broker_connection_retry_on_startup = True
# c_app.config_from_object("src.config")


@c_app.task()
def send_email(recipients: list[str], subject: str, body: str):

    message = create_message(
        recipients=recipients,
        subject=subject,
        body=body,
    )
    async_to_sync(mail.send_message)(message)
    print("email sent")
    