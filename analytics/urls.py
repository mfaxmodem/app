from django.urls import path
from .views import ChildReportView, RecommendationListView

urlpatterns = [
    # دریافت کارنامه: /api/v1/analytics/report/1/ (عدد 1 آیدی کودک است)
    path('report/<int:child_id>/', ChildReportView.as_view(), name='child-report'),
    
    # دریافت پیام‌ها: /api/v1/analytics/recommendations/1/
    path('recommendations/<int:child_id>/', RecommendationListView.as_view(), name='child-recs'),
]
