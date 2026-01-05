from django.contrib import admin
from .models import BotUser

@admin.register(BotUser)
class BotUserAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'telegram_id', 'username', 'balance', 'created_at')
    search_fields = ('telegram_id', 'username', 'full_name')
    list_editable = ('balance',)
    list_filter = ('created_at',)
