from django.urls import path
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)
from .views import RegisterView, ChildListCreateView, ChildDetailView

app_name = 'users'

urlpatterns = [
    # 1. احراز هویت (Auth)
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'), # دریافت توکن
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'), # تمدید توکن

    # 2. مدیریت کودکان (Children)
    path('children/', ChildListCreateView.as_view(), name='child-list-create'),
    path('children/<int:pk>/', ChildDetailView.as_view(), name='child-detail'),
]
