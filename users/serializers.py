from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Child

User = get_user_model()

class UserRegistrationSerializer(serializers.ModelSerializer):
    """
    برای ثبت نام اولیه والد
    """
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'phone_number', 'password']

    def create(self, validated_data):
        # ساخت کاربر با پسورد رمزنگاری شده
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email'),
            phone_number=validated_data.get('phone_number'),
            password=validated_data['password']
        )
        return user

class ChildSerializer(serializers.ModelSerializer):
    """
    مدیریت پروفایل کودکان
    """
    age_text = serializers.ReadOnlyField() # فیلد محاسباتی سن

    class Meta:
        model = Child
        fields = ['id', 'nickname', 'birth_date', 'gender', 'avatar', 'age_text']
        
    def create(self, validated_data):
        # کاربر لاگین شده به صورت خودکار به عنوان والد ست می‌شود
        user = self.context['request'].user
        child = Child.objects.create(parent=user, **validated_data)
        return child
