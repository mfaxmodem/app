from django.contrib import admin
from .models import IntelligenceType, Game, GameSkill, GameSession

@admin.register(IntelligenceType)
class IntelligenceAdmin(admin.ModelAdmin):
    list_display = ('title', 'code')
    search_fields = ('title',)

class GameSkillInline(admin.TabularInline):
    """این کلاس باعث می‌شود بتوانیم مهارت‌ها را داخل صفحه خود بازی اضافه کنیم"""
    model = GameSkill
    extra = 1

@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ('title', 'difficulty', 'is_active', 'created_at')
    list_filter = ('difficulty', 'is_active')
    search_fields = ('title',)
    inlines = [GameSkillInline] # نمایش جدول مهارت‌ها داخل بازی

@admin.register(GameSession)
class GameSessionAdmin(admin.ModelAdmin):
    """فقط خواندنی باشد بهتر است، چون لاگ‌ها نباید دستی تغییر کنند"""
    list_display = ('child', 'game', 'score', 'is_completed', 'start_time')
    list_filter = ('game', 'is_completed', 'start_time')
    search_fields = ('child__nickname', 'game__title')
    readonly_fields = ('start_time', 'play_data') # جلوگیری از دستکاری لاگ‌ها
