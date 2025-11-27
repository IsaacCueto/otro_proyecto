from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks')
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class TaskResource(models.Model):
    task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='resources')
    external_id = models.CharField(max_length=100)  # ID que viene de la API
    name = models.CharField(max_length=255)         # nombre o título del recurso
    extra_data = models.TextField(blank=True)       # opcional: JSON o texto con más info

    def __str__(self):
        return f"{self.name} (Task: {self.task.title})"
