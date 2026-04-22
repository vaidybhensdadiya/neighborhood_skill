from django.db import models
from django.conf import settings

class CreditTransaction(models.Model):
    TRANSACTION_TYPES = [
        ('EARN', 'Earn'),
        ('SPEND', 'Spend'),
        ('BONUS', 'Bonus'),
        ('REFUND', 'Refund'),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL,
                              on_delete=models.CASCADE,
                              related_name='transactions')
    task = models.ForeignKey('tasks.Task', on_delete=models.SET_NULL,
                             null=True, blank=True)
    amount = models.IntegerField()
    transaction_type = models.CharField(max_length=10, 
                                        choices=TRANSACTION_TYPES)
    description = models.CharField(max_length=255, blank=True, default='')
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.name} - {self.transaction_type} - {self.amount}"
