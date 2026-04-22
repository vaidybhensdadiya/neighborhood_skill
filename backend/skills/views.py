from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny, IsAdminUser
from .models import Skill
from .serializers import SkillSerializer

class SkillListView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def get(self, request):
        skills = Skill.objects.all().order_by('category', 'name')
        serializer = SkillSerializer(skills, many=True)
        return Response({'success': True, 'data': serializer.data})

    def post(self, request):
        if not request.user.is_staff:
            return Response({'error': 'Admin only'}, status=403)
        serializer = SkillSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response({'success': True, 'data': serializer.data})
        return Response(serializer.errors, status=400)
