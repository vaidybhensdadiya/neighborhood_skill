from django.db import models
from django.conf import settings

class Review(models.Model):
    task = models.ForeignKey('tasks.Task', on_delete=models.CASCADE,
                             related_name='reviews')
    reviewer = models.ForeignKey(settings.AUTH_USER_MODEL,
                                  on_delete=models.CASCADE,
                                  related_name='reviews_given')
    reviewee = models.ForeignKey(settings.AUTH_USER_MODEL,
                                  on_delete=models.CASCADE,
                                  related_name='reviews_received')
    rating = models.IntegerField(default=5)
    comment = models.TextField(blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Review by {self.reviewer} for {self.reviewee}"
