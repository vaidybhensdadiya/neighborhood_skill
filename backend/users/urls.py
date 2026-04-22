from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView
from .views import (RegisterView, LoginView, ProfileView,
                    AddSkillView, RemoveSkillView, PublicProfileView)

urlpatterns = [
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
    path('refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('add-skill/', AddSkillView.as_view(), name='add-skill'),
    path('my-skills/', AddSkillView.as_view(), name='my-skills'),
    path('remove-skill/<int:pk>/', RemoveSkillView.as_view(), 
         name='remove-skill'),
]
