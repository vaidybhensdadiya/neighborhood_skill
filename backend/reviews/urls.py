from django.urls import path
from .views import ReviewListCreateView, UserReviewsView

urlpatterns = [
    path('', ReviewListCreateView.as_view(), name='review-list'),
    path('user/<str:pk>/', UserReviewsView.as_view(), name='user-reviews'),
]
