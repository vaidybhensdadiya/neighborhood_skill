from django.db import models
from django.conf import settings

class Notification(models.Model):
    NOTIFICATION_TYPES = [
        ('TASK_APPLIED', 'Task Applied'),
        ('TASK_ACCEPTED', 'Task Accepted'),
        ('TASK_COMPLETED', 'Task Completed'),
        ('REVIEW_RECEIVED', 'Review Received'),
        ('CREDIT_EARNED', 'Credit Earned'),
        ('GENERAL', 'General'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL,
                              on_delete=models.CASCADE,
                              related_name='notifications')
    title = models.CharField(max_length=255)
    message = models.TextField()
    notification_type = models.CharField(max_length=20,
                                          choices=NOTIFICATION_TYPES,
                                          default='GENERAL')
    is_read = models.BooleanField(default=False)
    related_task = models.ForeignKey('tasks.Task',
                                      on_delete=models.SET_NULL,
                                      null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.name} - {self.title}"
