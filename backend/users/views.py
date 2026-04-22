from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import get_user_model, authenticate
from .models import UserSkill
from .serializers import (RegisterSerializer, UserProfileSerializer, 
                          UserSkillSerializer)

User = get_user_model()

class RegisterView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        serializer = RegisterSerializer(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            return Response({
                'success': True,
                'message': 'Registration successful',
                'data': {
                    'id': str(user.id),
                    'name': user.name,
                    'email': user.email,
                }
            }, status=201)
        return Response({
            'success': False,
            'errors': serializer.errors
        }, status=400)

class LoginView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        email = request.data.get('email', '').strip()
        password = request.data.get('password', '')
        
        if not email or not password:
            return Response({
                'success': False,
                'message': 'Email and password are required'
            }, status=400)

        user = authenticate(request, username=email, password=password)
        
        if user and user.is_active:
            refresh = RefreshToken.for_user(user)
            return Response({
                'success': True,
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'user': {
                    'id': str(user.id),
                    'name': user.name,
                    'email': user.email,
                    'credits_balance': user.credits_balance,
                    'city': user.city,
                    'area': user.area,
                }
            })
        return Response({
            'success': False,
            'message': 'Invalid email or password'
        }, status=401)

class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        serializer = UserProfileSerializer(request.user)
        return Response({
            'success': True,
            'data': serializer.data
        })

    def put(self, request):
        serializer = UserProfileSerializer(request.user, 
                                           data=request.data, 
                                           partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({'success': True, 'data': serializer.data})
        return Response({'success': False, 
                        'errors': serializer.errors}, status=400)

class AddSkillView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user_skills = UserSkill.objects.filter(
            user=request.user).select_related('skill')
        serializer = UserSkillSerializer(user_skills, many=True)
        return Response({'success': True, 'data': serializer.data})

    def post(self, request):
        try:
            from skills.models import Skill
            skill_id = request.data.get('skill')
            skill = Skill.objects.get(id=skill_id)
            user_skill, created = UserSkill.objects.get_or_create(
                user=request.user,
                skill=skill,
                defaults={
                    'experience_level': request.data.get(
                        'experience_level', 'BEGINNER'),
                    'years_experience': request.data.get(
                        'years_experience', 1),
                }
            )
            return Response({
                'success': True,
                'id': user_skill.id,
                'message': 'Skill added' if created else 'Already exists'
            })
        except Exception as e:
            return Response({
                'success': False, 
                'message': str(e)
            }, status=400)

class RemoveSkillView(APIView):
    permission_classes = [IsAuthenticated]

    def delete(self, request, pk):
        try:
            user_skill = UserSkill.objects.get(id=pk, user=request.user)
            user_skill.delete()
            return Response({'success': True, 'message': 'Skill removed'})
        except UserSkill.DoesNotExist:
            return Response({'success': False, 
                           'message': 'Not found'}, status=404)

class PublicProfileView(APIView):
    permission_classes = [AllowAny]
    authentication_classes = []

    def get(self, request, pk):
        try:
            user = User.objects.get(id=pk)
            serializer = UserProfileSerializer(user)
            return Response({'success': True, 'data': serializer.data})
        except User.DoesNotExist:
            return Response({'success': False, 
                           'message': 'Not found'}, status=404)
