import uuid
from django.db import models
from django.conf import settings

class Task(models.Model):
    STATUS_CHOICES = [
        ('OPEN', 'Open'),
        ('ACCEPTED', 'Accepted'),
        ('IN_PROGRESS', 'In Progress'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    ]
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, default='')
    skill_required = models.ForeignKey('skills.Skill', 
                                        on_delete=models.SET_NULL,
                                        null=True, blank=True)
    requester = models.ForeignKey(settings.AUTH_USER_MODEL,
                                   on_delete=models.CASCADE,
                                   related_name='requested_tasks')
    helper = models.ForeignKey(settings.AUTH_USER_MODEL,
                                on_delete=models.SET_NULL,
                                null=True, blank=True,
                                related_name='helping_tasks')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, 
                              default='OPEN')
    credits_offered = models.IntegerField(default=10)
    scheduled_time = models.DateTimeField(null=True, blank=True)
    location_text = models.CharField(max_length=255, blank=True, default='')
    latitude = models.DecimalField(max_digits=9, decimal_places=6,
                                   null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6,
                                    null=True, blank=True)
    applicants = models.ManyToManyField(settings.AUTH_USER_MODEL,
                                         related_name='applied_tasks',
                                         blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.title} ({self.status})"
