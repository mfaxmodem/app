import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = os.environ.get("SECRET_KEY", "unsafe-secret-key")
DEBUG = bool(os.environ.get("DEBUG", True))
ALLOWED_HOSTS = os.environ.get("ALLOWED_HOSTS", "").split(",")

# 1. اپلیکیشن‌ها
INSTALLED_APPS = [
    'jazzmin',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    
    # Third Party
    'rest_framework',
    'drf_yasg',
    'corsheaders',
    
    # Local Apps
    'users',
    'games',
    'analytics',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware', # اضافه شد
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    # میدل‌ور زبان (خیلی مهم برای فارسی)
    'django.middleware.locale.LocaleMiddleware', 
]

ROOT_URLCONF = 'config.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'config.wsgi.application'

# 2. دیتابیس (اتصال به داکر)
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('POSTGRES_DB'),
        'USER': os.environ.get('POSTGRES_USER'),
        'PASSWORD': os.environ.get('POSTGRES_PASSWORD'),
        'HOST': os.environ.get('POSTGRES_HOST'),
        'PORT': os.environ.get('POSTGRES_PORT'),
    }
}

# 3. مدل کاربر اختصاصی
AUTH_USER_MODEL = 'users.User'

# 4. تنظیمات زبان و زمان (فارسی سازی کامل)
LANGUAGE_CODE = 'fa-ir'  # زبان پیش‌فرض فارسی
TIME_ZONE = 'Asia/Tehran' # ساعت ایران
USE_I18N = True
USE_TZ = True

# 5. فایل‌های استاتیک و فونت
STATIC_URL = '/static/'
MEDIA_URL = '/media/'  # <--- حتما باید media داشته باشد
MEDIA_ROOT = BASE_DIR / 'media'
STATICFILES_DIRS = [
    BASE_DIR / "assets", # اینجا جایی است که فونت و css را گذاشتیم
]

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'


REST_FRAMEWORK = {
    # احراز هویت پیش‌فرض با JWT
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication',
    ),
    
    
    # پرمیشن پیش‌فرض (همه جا قفل است مگر جایی که باز کنیم)
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated',
    ),
    # --- اضافه شده: کنترل سرعت ---
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle', # برای کاربران ناشناس
        'rest_framework.throttling.UserRateThrottle'  # برای کاربران لاگین شده
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '100/day',   # ناشناس: روزی 100 تا
        'user': '1000/day',  # لاگین شده: روزی 1000 تا
        'burst': '60/min',   # (می‌توانید اسکوپ اختصاصی تعریف کنید)
    }
}

from datetime import timedelta

SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(days=1), # توکن تا 1 روز معتبر است
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
}

# تنظیمات تم Jazzmin
JAZZMIN_SETTINGS = {
    "site_title": "باغچه استعداد",
    "site_header": "مدیریت باغچه",
    "site_brand": "باغچه استعداد",
    "welcome_sign": "به پنل مدیریت خوش آمدید",
    "copyright": "Talent Garden Ltd",
    
    # منوی سمت راست برای کاربران
    "user_avatar": None,
    
    # لینک‌های بالای صفحه
    "topmenu_links": [
        {"name": "صفحه اصلی",  "url": "admin:index", "permissions": ["auth.view_user"]},
    ],

    # فعال‌سازی استایل سفارشی ما (برای فونت وزیر)
    #"custom_css": "css/admin_font.css",
    
    "custom_js": None,
    "custom_css": None,
    
    # آیکون‌ها (اختیاری)
    "icons": {
        "auth": "fas fa-users-cog",
        "users.User": "fas fa-user",
        "users.Child": "fas fa-child",
    },
}

# تم رنگی (اختیاری)
JAZZMIN_UI_TWEAKS = {
    "theme": "flatly", 
    #"rtl": True,  # یا "darkly" برای دارک مود
    #"dark_mode_theme": "darkly",
}


# تنظیمات نمایش باکس توکن در Swagger
SWAGGER_SETTINGS = {
    'SECURITY_DEFINITIONS': {
        'Bearer': {
            'type': 'apiKey',
            'name': 'Authorization',
            'in': 'header'
        }
    }
}
# بهینه‌سازی فایل‌های استاتیک برای پروداکشن
STATICFILES_STORAGE = "whitenoise.storage.CompressedManifestStaticFilesStorage"
