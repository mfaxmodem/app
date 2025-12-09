from django.db import models
from django.utils.translation import gettext_lazy as _
from users.models import Child

class IntelligenceType(models.Model):
    """
    تعریف انواع هوش گاردنر (مثل: هوش فضایی، هوش منطقی، و...)
    این جدول معمولا ثابت است و توسط ادمین پر می‌شود.
    """
    code = models.CharField(max_length=50, unique=True, help_text="شناسه یکتا برای استفاده در کد (مثلا: spatial)")
    title = models.CharField(_("عنوان هوش"), max_length=100)
    description = models.TextField(_("توضیحات"), blank=True)
    icon = models.ImageField(_("آیکون"), upload_to='intelligence/icons/', blank=True, null=True)

    class Meta:
        verbose_name = _("نوع هوش")
        verbose_name_plural = _("انواع هوش")

    def __str__(self):
        return self.title


class Game(models.Model):
    """
    جدول مادر بازی‌ها.
    تنظیمات بازی (مثل تعداد مهره‌ها، زمان و...) در JSON ذخیره می‌شود
    تا بدون آپدیت اپلیکیشن، بتوانیم بازی را سخت/آسان کنیم.
    """
    DIFFICULTY_CHOICES = [
        (1, _("ساده (1-3 سال)")),
        (2, _("متوسط (3-5 سال)")),
        (3, _("پیشرفته (5-7 سال)")),
    ]

    title = models.CharField(_("نام بازی"), max_length=100)
    is_active = models.BooleanField(_("فعال است؟"), default=True)
    difficulty = models.IntegerField(_("سطح دشواری"), choices=DIFFICULTY_CHOICES, default=1)
    thumbnail = models.ImageField(_("تصویر بازی"), upload_to='games/thumbnails/', blank=True, null=True)
    
    # تنظیمات داینامیک بازی (Server-Driven UI)
    config_params = models.JSONField(
        _("تنظیمات بازی"), 
        default=dict, 
        help_text=_("تنظیمات JSON مثل: {'timer': 60, 'item_count': 5}")
    )
    
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = _("بازی")
        verbose_name_plural = _("بازی‌ها")

    def __str__(self):
        return self.title


class GameSkill(models.Model):
    """
    مشخص می‌کند هر بازی چه هوشی را می‌سنجد و با چه وزنی.
    مثلا: بازی 'جورچین' -> 80% هوش فضایی + 20% هوش منطقی
    """
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='skills')
    intelligence = models.ForeignKey(IntelligenceType, on_delete=models.CASCADE)
    weight_percentage = models.PositiveIntegerField(_("وزن تاثیر (درصد)"), default=100)

    class Meta:
        verbose_name = _("مهارت بازی")
        verbose_name_plural = _("مهارت‌های بازی")


class GameSession(models.Model):
    """
    مهمترین جدول برای هوش مصنوعی.
    هر بار که کودک دکمه Play را می‌زند، یک رکورد اینجا ثبت می‌شود.
    """
    child = models.ForeignKey(Child, on_delete=models.CASCADE, related_name='game_sessions')
    game = models.ForeignKey(Game, on_delete=models.CASCADE)
    start_time = models.DateTimeField(auto_now_add=True)
    end_time = models.DateTimeField(null=True, blank=True)
    
    # نمره خام که اپلیکیشن محاسبه کرده (مثلا 3 ستاره)
    score = models.IntegerField(_("امتیاز کسب شده"), default=0)
    
    # تمام حرکات کودک (تاچ‌ها، مکث‌ها، خطاها) اینجا ذخیره می‌شود
    play_data = models.JSONField(_("لاگ دقیق بازی"), default=dict, blank=True)
    
    is_completed = models.BooleanField(_("بازی تمام شد؟"), default=False)

    class Meta:
        verbose_name = _("نشست بازی")
        verbose_name_plural = _("تاریخچه بازی‌ها")
        ordering = ['-start_time']

    def __str__(self):
        return f"{self.child.nickname} - {self.game.title}"
