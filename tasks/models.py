from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _
# Import locally in save to avoid circular imports? No, services depends on Task?
# If services imports Task, then models importing services is circular.
# Solution: Put calculate_priority logic in model or utils that doesn't import models.
# Re-implement logic here or use a utils file that accepts data, not model instance?
# Or import inside method.

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='projects')
    created_at = models.DateTimeField(auto_now_add=True)
    is_archived = models.BooleanField(default=False)
    
    def __str__(self):
        return self.title

class Tag(models.Model):
    label = models.CharField(max_length=50)
    color = models.CharField(max_length=20, default='blue', help_text="CSS color class or hex")
    
    def __str__(self):
        return self.label

class Task(models.Model):
    class Status(models.TextChoices):
        TODO = 'TODO', _('To Do')
        IN_PROGRESS = 'IN_PROGRESS', _('In Progress')
        DONE = 'DONE', _('Done')
        
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.TODO)
    priority = models.IntegerField(default=1, choices=[(i, i) for i in range(1, 6)], help_text="1 (Low) to 5 (High)")
    deadline = models.DateTimeField(null=True, blank=True)
    
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name='tasks')
    assigned_to = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='assigned_tasks')
    tags = models.ManyToManyField(Tag, blank=True)
    
    # For Heuristics
    complexity = models.IntegerField(default=3, help_text="Estimated complexity 1-10", choices=[(i, i) for i in range(1, 11)])
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        # Auto-calculate priority if it is 1 (default) and deadline exists
        if self.priority == 1 and self.deadline:
            from .services import calculate_priority
            # We pass self. But services.py imports Task?
            # Let's check services.py content.
            # services.py imports Task only in suggest_next_task. calculate_priority takes 'task' arg.
            # But suggests_next_task does 'from .models import Task'.
            # So models -> services -> models (inside function) is fine.
            self.priority = calculate_priority(self)
            
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.title

class SubTask(models.Model):
    title = models.CharField(max_length=200)
    is_completed = models.BooleanField(default=False)
    parent_task = models.ForeignKey(Task, on_delete=models.CASCADE, related_name='subtasks')
    
    def __str__(self):
        return self.title
