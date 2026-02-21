from django.utils import timezone
from datetime import timedelta

def calculate_priority(task):
    """
    Calculates task priority based on deadline and complexity.
    Returns an integer 1-5.
    """
    score = 1
    
    if not task.deadline:
        return 1
        
    now = timezone.now()
    time_remaining = task.deadline - now
    
    # Deadline factor
    if time_remaining < timedelta(days=1):
        score += 3  # Immediate boost
    elif time_remaining < timedelta(days=3):
        score += 2
    elif time_remaining < timedelta(days=7):
        score += 1
        
    # Complexity factor (Higher complexity might need higher attention or breakdown, 
    # but strictly for priority order, maybe complex tasks due soon are critical)
    if task.complexity >= 8:
        score += 1
        
    # Cap at 5
    return min(score, 5)

def suggest_next_task(user):
    """
    Suggests the next task for the user to work on.
    """
    from .models import Task
    tasks = Task.objects.filter(assigned_to=user, status__in=[Task.Status.TODO, Task.Status.IN_PROGRESS])
    
    # Sort by calculated priority dynamic or stored?
    # For now, rely on stored priority which should be updated signals or cron.
    return tasks.order_by('-priority', 'deadline').first()
