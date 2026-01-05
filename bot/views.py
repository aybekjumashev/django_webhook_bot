import json
from django.http import JsonResponse, HttpResponse
from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from aiogram.types import Update
from aiogram import Bot
from aiogram.enums import ParseMode

from .engine.loader import dp, BOT_TOKEN, SECRET_TOKEN
from .engine.handlers import router
from aiogram.client.default import DefaultBotProperties

if not dp.sub_routers:
    dp.include_router(router)

@method_decorator(csrf_exempt, name='dispatch')
class WebhookView(View):
    async def get(self, request, *args, **kwargs):
        return HttpResponse("Bot webhook is working!")

    async def post(self, request, *args, **kwargs):
        if request.headers.get('X-Telegram-Bot-Api-Secret-Token') != SECRET_TOKEN:
            return HttpResponse("Invalid secret token", status=403)
            
        try:
            body_unicode = request.body.decode('utf-8')
            update_data = json.loads(body_unicode)
            
            update = Update.model_validate(update_data)
            
            async with Bot(token=BOT_TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML)).context() as bot:
                await dp.feed_update(bot, update)
            
            return JsonResponse({"status": "ok"})
        except Exception as e:
            print(f"Webhook error: {e}")
            return HttpResponse("Error", status=400)