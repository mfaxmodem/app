from rest_framework import serializers
from .models import Game, GameSession, IntelligenceType, GameSkill

class IntelligenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = IntelligenceType
        fields = ['id', 'code', 'title', 'icon']

class GameSkillSerializer(serializers.ModelSerializer):
    # برای اینکه اسم هوش را هم بفرستیم، نه فقط آیدی آن را
    intelligence = IntelligenceSerializer(read_only=True)
    
    class Meta:
        model = GameSkill
        fields = ['intelligence', 'weight_percentage']

class GameListSerializer(serializers.ModelSerializer):
    """
    این سریالایزر برای لیست بازی‌هاست (اطلاعات خلاصه)
    """
    class Meta:
        model = Game
        fields = ['id', 'title', 'difficulty', 'thumbnail', 'is_active']

class GameDetailSerializer(serializers.ModelSerializer):
    """
    این سریالایزر برای وقتی است که وارد بازی می‌شوند (اطلاعات کامل + کانفیگ)
    """
    skills = GameSkillSerializer(many=True, read_only=True)
    
    class Meta:
        model = Game
        fields = ['id', 'title', 'difficulty', 'thumbnail', 'config_params', 'skills']

class GameSessionSerializer(serializers.ModelSerializer):
    """
    برای دریافت نتیجه بازی از سمت موبایل
    """
    class Meta:
        model = GameSession
        fields = ['id', 'game', 'child', 'score', 'play_data', 'is_completed', 'start_time', 'end_time']
        read_only_fields = ['id', 'start_time']
