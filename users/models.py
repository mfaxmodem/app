from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.translation import gettext_lazy as _
from datetime import date

class User(AbstractUser):
    is_premium = models.BooleanField(
        default=False, 
        verbose_name=_("اشتراک ویژه"),
        help_text=_("آیا کاربر هزینه اشتراک را پرداخت کرده است؟")
    )
    phone_number = models.CharField(
        max_length=15, 
        blank=True, 
        null=True,
        verbose_name=_("شماره موبایل")
    )

    class Meta:
        verbose_name = _("کاربر")
        verbose_name_plural = _("کاربران")

class Child(models.Model):
    GENDER_CHOICES = [
        ('M', _('پسر')),
        ('F', _('دختر')),
    ]

    parent = models.ForeignKey(
        User, 
        on_delete=models.CASCADE, 
        related_name='children',
        verbose_name=_("والد (کاربر)")
    )
    nickname = models.CharField(max_length=50, verbose_name=_("نام مستعار"))
    birth_date = models.DateField(verbose_name=_("تاریخ تولد"))
    gender = models.CharField(
        max_length=1, 
        choices=GENDER_CHOICES, 
        verbose_name=_("جنسیت")
    )
    avatar = models.ImageField(
        upload_to='children/avatars/', 
        blank=True, 
        null=True,
        verbose_name=_("تصویر پروفایل")
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_("تاریخ ثبت"))

    class Meta:
        verbose_name = _("کودک")
        verbose_name_plural = _("کودکان")

    def __str__(self):
        return self.nickname

    @property
    def age_text(self):
        today = date.today()
        months = (today.year - self.birth_date.year) * 12 + (today.month - self.birth_date.month)
        years = months // 12
        m = months % 12
        return f"{years} سال و {m} ماه"
    age_text.fget.short_description = _("سن کودک")

    @property
    def age_in_months(self):
        """محاسبه دقیق سن به ماه برای هوش مصنوعی"""
        today = date.today()
        # فرمول: (اختلاف سال * 12) + اختلاف ماه
        return (today.year - self.birth_date.year) * 12 + (today.month - self.birth_date.month)
