from django.db import models
from django.utils.translation import gettext_lazy as _
from users.models import Child
from games.models import IntelligenceType

class ChildScore(models.Model):
    """
    کارنامه زنده کودک.
    این جدول نشان می‌دهد کودک در هر هوش، چه سطحی دارد (0 تا 100).
    """
    child = models.ForeignKey(Child, on_delete=models.CASCADE, related_name='scores')
    intelligence = models.ForeignKey(IntelligenceType, on_delete=models.CASCADE)
    
    score = models.IntegerField(_("امتیاز فعلی"), default=0)
    level = models.IntegerField(_("سطح تسلط"), default=1) # سطح 1، 2، 3
    
    last_updated = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = _("امتیاز هوش")
        verbose_name_plural = _("کارنامه هوش کودکان")
        unique_together = ('child', 'intelligence') # هر کودک برای هر هوش فقط یک رکورد دارد

    def __str__(self):
        return f"{self.child} - {self.intelligence}: {self.score}"

class AIRecommendation(models.Model):
    """
    پیشنهاداتی که هوش مصنوعی برای والدین تولید می‌کند.
    مثلا: 'تمرکز کودک شما عالی است، حالا بازی‌های شنیداری را امتحان کنید.'
    """
    child = models.ForeignKey(Child, on_delete=models.CASCADE)
    message = models.TextField(_("پیام هوش مصنوعی"))
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        verbose_name = _("پیشنهاد هوشمند")
        verbose_name_plural = _("پیشنهادات AI")
