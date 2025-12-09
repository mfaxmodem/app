from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Child

# تنظیمات کلی هدر پنل ادمین
admin.site.site_header = "مدیریت باغچه استعداد"
admin.site.site_title = "پنل مدیریت"
admin.site.index_title = "خوش آمدید"

class ChildInline(admin.TabularInline):
    model = Child
    extra = 0
    verbose_name = "کودک"
    verbose_name_plural = "کودکان من"

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = ('username', 'email', 'phone_number', 'is_premium', 'date_joined')
    list_filter = ('is_premium', 'date_joined')
    fieldsets = UserAdmin.fieldsets + (
        ('اطلاعات تکمیلی', {'fields': ('phone_number', 'is_premium')}),
    )
    inlines = [ChildInline]

    # اینجا فونت را تزریق می‌کنیم
    class Media:
        css = {
            'all': ('css/admin_font.css',)
        }

@admin.register(Child)
class ChildAdmin(admin.ModelAdmin):
    list_display = ('nickname', 'parent', 'age_text', 'gender', 'created_at')
    list_filter = ('gender', 'created_at')
    search_fields = ('nickname', 'parent__username')

    # اینجا هم فونت را تزریق می‌کنیم
    class Media:
        css = {
            'all': ('css/admin_font.css',)
        }
