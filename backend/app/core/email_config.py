from fastapi_mail import ConnectionConfig
from app.core.config import settings



conf = ConnectionConfig(
    MAIL_SERVER='smtp.gmail.com',
    MAIL_PORT=587,
    MAIL_USERNAME=settings.MAIL_USERNAME,
    MAIL_PASSWORD=settings.MAIL_PASSWORD,
    MAIL_FROM=settings.MAIL_FROM,
    MAIL_STARTTLS=True,
    MAIL_SSL_TLS=False,
    MAIL_DEBUG=True,        # 👈 shows detailed email logs
    USE_CREDENTIALS=True
)