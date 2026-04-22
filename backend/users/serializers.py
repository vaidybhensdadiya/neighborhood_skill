from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.utils import timezone
from .models import UserSkill

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=4)
    name = serializers.CharField(required=True)

    class Meta:
        model = User
        fields = ['name', 'email', 'password', 'phone', 'city', 'area']

    def create(self, validated_data):
        password = validated_data.pop('password')
        user = User(
            email=validated_data.get('email'),
            name=validated_data.get('name', ''),
            phone=validated_data.get('phone', ''),
            city=validated_data.get('city', ''),
            area=validated_data.get('area', ''),
            first_name=validated_data.get('name', ''),
            last_name='',
            date_joined=timezone.now(),
            credits_balance=100,
            is_active=True,
            is_staff=False,
        )
        user.set_password(password)
        user.save()
        return user

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'name', 'email', 'phone', 'city', 'area',
                  'credits_balance', 'is_verified', 'bio', 'created_at']
        read_only_fields = ['id', 'email', 'credits_balance',
                           'is_verified', 'created_at']

class UserSkillSerializer(serializers.ModelSerializer):
    skill_name = serializers.CharField(source='skill.name', read_only=True)
    skill_icon = serializers.CharField(source='skill.icon', read_only=True)
    skill_id = serializers.IntegerField(source='skill.id', read_only=True)

    class Meta:
        model = UserSkill
        fields = ['id', 'skill_id', 'skill_name', 'skill_icon',
                  'experience_level', 'years_experience', 'is_available']
