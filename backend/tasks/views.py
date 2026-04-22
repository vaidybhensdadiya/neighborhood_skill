from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils import timezone
from .models import Task
from .serializers import TaskSerializer
from credits.models import CreditTransaction

class TaskListCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        try:
            status_filter = request.query_params.get('status', None)
            tasks = Task.objects.all().order_by('-created_at')
            if status_filter:
                tasks = tasks.filter(status=status_filter)
            serializer = TaskSerializer(tasks, many=True)
            return Response({'success': True, 'data': serializer.data})
        except Exception as e:
            return Response({'success': False, 
                           'message': str(e)}, status=500)

    def post(self, request):
        try:
            serializer = TaskSerializer(data=request.data)
            if serializer.is_valid():
                task = serializer.save(requester=request.user)
                return Response({
                    'success': True,
                    'data': TaskSerializer(task).data
                }, status=201)
            return Response({
                'success': False,
                'errors': serializer.errors
            }, status=400)
        except Exception as e:
            return Response({'success': False, 
                           'message': str(e)}, status=500)

class TaskDetailView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        try:
            task = Task.objects.get(pk=pk)
            serializer = TaskSerializer(task)
            return Response({'success': True, 'data': serializer.data})
        except Task.DoesNotExist:
            return Response({'success': False, 
                           'message': 'Not found'}, status=404)

class MyTasksView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        tasks = Task.objects.filter(
            requester=request.user).order_by('-created_at')
        serializer = TaskSerializer(tasks, many=True)
        return Response({'success': True, 'data': serializer.data})

class HelpingTasksView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        tasks = Task.objects.filter(
            helper=request.user).order_by('-created_at')
        serializer = TaskSerializer(tasks, many=True)
        return Response({'success': True, 'data': serializer.data})

class TaskApplyView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        try:
            task = Task.objects.get(pk=pk)
            if task.requester == request.user:
                return Response({'success': False,
                               'message': 'Cannot apply to own task'}, 
                              status=400)
            if task.status != 'OPEN':
                return Response({'success': False,
                               'message': 'Task not open'}, status=400)
            task.applicants.add(request.user)
            return Response({'success': True, 
                           'message': 'Applied successfully'})
        except Task.DoesNotExist:
            return Response({'success': False, 
                           'message': 'Not found'}, status=404)

class TaskAcceptView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk, user_id):
        try:
            from django.contrib.auth import get_user_model
            User = get_user_model()
            task = Task.objects.get(pk=pk)
            if task.requester != request.user:
                return Response({'success': False,
                               'message': 'Not authorized'}, status=403)
            helper = User.objects.get(id=user_id)
            task.helper = helper
            task.status = 'ACCEPTED'
            task.save()
            return Response({'success': True, 
                           'message': 'Helper accepted'})
        except Task.DoesNotExist:
            return Response({'success': False,
                           'message': 'Not found'}, status=404)

class TaskCompleteView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        try:
            task = Task.objects.get(pk=pk)
            if task.helper != request.user:
                return Response({'success': False,
                               'message': 'Not authorized'}, status=403)
            task.status = 'COMPLETED'
            task.completed_at = timezone.now()
            task.save()

            # Transfer credits
            credits = task.credits_offered
            requester = task.requester
            helper = task.helper

            requester.credits_balance -= credits
            requester.save()
            helper.credits_balance += credits
            helper.save()

            CreditTransaction.objects.create(
                user=requester, task=task,
                amount=credits, transaction_type='SPEND',
                description=f'Payment for task: {task.title}'
            )
            CreditTransaction.objects.create(
                user=helper, task=task,
                amount=credits, transaction_type='EARN',
                description=f'Earned for task: {task.title}'
            )
            return Response({'success': True, 
                           'message': 'Task completed! Credits transferred.'})
        except Task.DoesNotExist:
            return Response({'success': False,
                           'message': 'Not found'}, status=404)

class TaskCancelView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        try:
            task = Task.objects.get(pk=pk)
            if task.requester != request.user:
                return Response({'success': False,
                               'message': 'Not authorized'}, status=403)
            task.status = 'CANCELLED'
            task.save()
            return Response({'success': True, 'message': 'Task cancelled'})
        except Task.DoesNotExist:
            return Response({'success': False,
                           'message': 'Not found'}, status=404)

class TaskApplicantsView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        try:
            task = Task.objects.get(pk=pk)
            from users.serializers import UserProfileSerializer
            applicants = task.applicants.all()
            serializer = UserProfileSerializer(applicants, many=True)
            return Response({'success': True, 'data': serializer.data})
        except Task.DoesNotExist:
            return Response({'success': False,
                           'message': 'Not found'}, status=404)

class TaskMatchesView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        return Response({'success': True, 'matches': []})
