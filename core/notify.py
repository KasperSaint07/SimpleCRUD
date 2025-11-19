import requests
from django.conf import settings

def notify_user_created(user):
    token, chat = settings.TELEGRAM_BOT_TOKEN, settings.TELEGRAM_CHAT_ID
    if not token or not chat:
        return
    url = f"https://api.telegram.org/bot8498689822:AAHrK_u_oq0BDUNvIhRLcXj5mqPynN_eMIA/sendMessage"
    try:
        print("BOT:", bool(settings.TELEGRAM_BOT_TOKEN), "CHAT:", settings.TELEGRAM_CHAT_ID)
        requests.post(url, data={"chat_id": chat, "text": f"New user created: {user.username}"}, timeout=5)
    except Exception:
        pass
