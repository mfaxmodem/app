from rest_framework import generics, permissions, serializers
from .models import ChildScore, AIRecommendation

# 1. سریالایزرها (همینجا تعریف میکنیم برای سرعت)
class ChildScoreSerializer(serializers.ModelSerializer):
    intelligence_name = serializers.CharField(source='intelligence.title')
    intelligence_icon = serializers.ImageField(source='intelligence.icon')
    
    class Meta:
        model = ChildScore
        fields = ['intelligence_name', 'intelligence_icon', 'score', 'level']

class RecommendationSerializer(serializers.ModelSerializer):
    class Meta:
        model = AIRecommendation
        fields = ['message', 'created_at', 'is_read']

# 2. ویوها
class ChildReportView(generics.ListAPIView):
    """نمایش کارنامه هوش یک کودک"""
    serializer_class = ChildScoreSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        child_id = self.kwargs['child_id']
        # چک میکنیم که کودک متعلق به همین والد باشد (امنیت)
        return ChildScore.objects.filter(child_id=child_id, child__parent=self.request.user)

class RecommendationListView(generics.ListAPIView):
    """نمایش پیام‌های هوش مصنوعی"""
    serializer_class = RecommendationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        child_id = self.kwargs['child_id']
        return AIRecommendation.objects.filter(child_id=child_id, child__parent=self.request.user).order_by('-created_at')
