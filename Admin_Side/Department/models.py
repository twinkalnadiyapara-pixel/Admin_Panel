from django.db import models

# Create your models here.
class Department(models.Model):
    department_name = models.CharField(max_length=50, unique=True)
    department_code = models.CharField(max_length=50, unique=True)
    department_description = models.TextField()
    is_active = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)