from asgiref.sync import sync_to_async
from bot.models import BotUser

@sync_to_async
def register_user(telegram_id, username, full_name):
    user, created = BotUser.objects.get_or_create(
        telegram_id=telegram_id,
        defaults={'username': username, 'full_name': full_name}
    )
    return created
