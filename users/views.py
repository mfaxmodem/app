from rest_framework import generics, permissions
from .serializers import UserRegistrationSerializer, ChildSerializer
from .models import Child

class RegisterView(generics.CreateAPIView):
    """
    ثبت نام کاربر جدید (والد)
    """
    serializer_class = UserRegistrationSerializer
    permission_classes = [permissions.AllowAny] # همه می‌توانند ثبت نام کنند

class ChildListCreateView(generics.ListCreateAPIView):
    """
    لیست کودکان من + افزودن کودک جدید
    """
    serializer_class = ChildSerializer
    permission_classes = [permissions.IsAuthenticated] # فقط کاربر لاگین شده

    def get_queryset(self):
        # فقط کودکانِ خودِ کاربر را برگردان (نه همه بچه‌های دیتابیس!)
        return Child.objects.filter(parent=self.request.user)

class ChildDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    ویرایش یا حذف یک کودک خاص
    """
    serializer_class = ChildSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Child.objects.filter(parent=self.request.user)
