from django.db import models

class BotUser(models.Model):
    telegram_id = models.BigIntegerField(unique=True, verbose_name="Telegram ID")
    username = models.CharField(max_length=255, null=True, blank=True, verbose_name="Username")
    full_name = models.CharField(max_length=255, null=True, blank=True, verbose_name="Fullname")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Registration date")

    def __str__(self):
        return f"{self.full_name} ({self.telegram_id})"

    class Meta:
        verbose_name = "BotUser"
        verbose_name_plural = "BotUsers"
