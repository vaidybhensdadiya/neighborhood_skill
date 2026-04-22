from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, UserSkill

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ['name', 'email', 'city', 'credits_balance', 
                    'is_verified', 'created_at']
    list_filter = ['is_verified', 'is_staff', 'city']
    search_fields = ['name', 'email']
    ordering = ['-created_at']
    fieldsets = (
        (None, {'fields': ('email', 'password')}),
        ('Personal', {'fields': ('name', 'phone', 'bio', 
                                 'profile_picture')}),
        ('Location', {'fields': ('city', 'area', 
                                 'latitude', 'longitude')}),
        ('Credits', {'fields': ('credits_balance', 'is_verified')}),
        ('Permissions', {'fields': ('is_active', 'is_staff', 
                                    'is_superuser', 'groups', 
                                    'user_permissions')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'name', 'password1', 'password2'),
        }),
    )

@admin.register(UserSkill)
class UserSkillAdmin(admin.ModelAdmin):
    list_display = ['user', 'skill', 'experience_level']
