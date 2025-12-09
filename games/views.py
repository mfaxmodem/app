from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Game, GameSession
from .serializers import GameListSerializer, GameDetailSerializer, GameSessionSerializer
from analytics.engine import TalentEngine


class GameListView(generics.ListAPIView):
    """
    لیست تمام بازی‌های فعال را برمی‌گرداند.
    """
    queryset = Game.objects.filter(is_active=True)
    serializer_class = GameListSerializer
    permission_classes = [permissions.AllowAny] # فعلا همه بتوانند ببینند (بعدا محدود می‌کنیم)
    def get_queryset(self):
        # بهینه‌سازی: فقط بازی‌های فعال را بگیر 
        # و همزمان (در یک کوئری) مهارت‌هایش را هم بارگذاری کن
        return Game.objects.filter(is_active=True).prefetch_related('skills__intelligence')

class GameDetailView(generics.RetrieveAPIView):
    """
    جزئیات یک بازی خاص (شامل کانفیگ JSON) را برمی‌گرداند.
    """
    queryset = Game.objects.all()
    serializer_class = GameDetailSerializer
    permission_classes = [permissions.AllowAny]
    def get_queryset(self):
        return Game.objects.all().prefetch_related('skills__intelligence')

class SubmitGameResultView(generics.CreateAPIView):
    """
    این API توسط اپلیکیشن صدا زده می‌شود تا نتیجه بازی ثبت شود.
    """
    queryset = GameSession.objects.all()
    serializer_class = GameSessionSerializer
    permission_classes = [permissions.IsAuthenticated] # فقط کاربر لاگین شده می‌تواند نتیجه ثبت کند

    def perform_create(self, serializer):
        # اینجا می‌توانیم بعداً لاجیک هوش مصنوعی را صدا بزنیم
                # 1. ذخیره در دیتابیس
        instance = serializer.save()
                # 2. روشن کردن موتور هوش مصنوعی
        engine = TalentEngine()
        engine.process_session(instance.id)
