from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from .models import Review
from .serializers import ReviewSerializer

class ReviewListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = ReviewSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(reviewer=request.user)
            return Response({'success': True, 'data': serializer.data}, 
                          status=201)
        return Response({'success': False, 
                        'errors': serializer.errors}, status=400)

class UserReviewsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        reviews = Review.objects.filter(reviewee_id=pk)
        serializer = ReviewSerializer(reviews, many=True)
        return Response({'success': True, 'data': serializer.data})
