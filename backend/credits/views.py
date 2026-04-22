from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import CreditTransaction
from .serializers import CreditTransactionSerializer

class CreditBalanceView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        return Response({
            'success': True,
            'data': {'balance': request.user.credits_balance}
        })

class CreditHistoryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        transactions = CreditTransaction.objects.filter(
            user=request.user).order_by('-timestamp')
        serializer = CreditTransactionSerializer(transactions, many=True)
        return Response({'success': True, 'data': serializer.data})
