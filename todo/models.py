from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    # Links each task to a specific user account
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True) 
    task = models.CharField(max_length=250)
    is_completed = models.BooleanField(default=False)
    
    # New field to track admin assignments for permission logic
    created_by_admin = models.BooleanField(default=False) 
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.task