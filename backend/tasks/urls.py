from django.urls import path
from .views import (TaskListCreateView, TaskDetailView,
                    MyTasksView, HelpingTasksView,
                    TaskApplyView, TaskAcceptView,
                    TaskCompleteView, TaskCancelView,
                    TaskApplicantsView, TaskMatchesView)

urlpatterns = [
    path('', TaskListCreateView.as_view(), name='task-list'),
    path('my-tasks/', MyTasksView.as_view(), name='my-tasks'),
    path('helping/', HelpingTasksView.as_view(), name='helping'),
    path('<str:pk>/', TaskDetailView.as_view(), name='task-detail'),
    path('<str:pk>/apply/', TaskApplyView.as_view(), name='task-apply'),
    path('<str:pk>/accept/<str:user_id>/', TaskAcceptView.as_view(), 
         name='task-accept'),
    path('<str:pk>/complete/', TaskCompleteView.as_view(), 
         name='task-complete'),
    path('<str:pk>/cancel/', TaskCancelView.as_view(), 
         name='task-cancel'),
    path('<str:pk>/applicants/', TaskApplicantsView.as_view(), 
         name='task-applicants'),
    path('<str:pk>/matches/', TaskMatchesView.as_view(), 
         name='task-matches'),
]
