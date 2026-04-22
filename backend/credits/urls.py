from django.urls import path
from .views import CreditBalanceView, CreditHistoryView

urlpatterns = [
    path('balance/', CreditBalanceView.as_view(), name='credit-balance'),
    path('history/', CreditHistoryView.as_view(), name='credit-history'),
]
