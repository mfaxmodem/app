from django.urls import path
from .views import GameListView, GameDetailView, SubmitGameResultView

app_name = 'games'

urlpatterns = [
    # آدرس دریافت لیست بازی‌ها
    # مثال: /api/v1/games/
    path('', GameListView.as_view(), name='game-list'),

    # آدرس دریافت جزئیات یک بازی خاص
    # مثال: /api/v1/games/1/
    path('<int:pk>/', GameDetailView.as_view(), name='game-detail'),

    # آدرس ثبت نتیجه بازی
    # مثال: /api/v1/games/submit/
    path('submit/', SubmitGameResultView.as_view(), name='game-submit'),
]
