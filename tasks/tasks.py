from celery import shared_task
from django.core.mail import send_mail
from django.conf import settings
from .models import Task

@shared_task
def send_task_assignment_email(task_id):
    try:
        task = Task.objects.get(id=task_id)
        if task.assigned_to and task.assigned_to.email:
            send_mail(
                subject=f'New Task Assigned: {task.title}',
                message=f'You have been assigned to task: {task.title}\nDeadline: {task.deadline}\nPriority: {task.priority}',
                from_email=None, # Uses DEFAULT_FROM_EMAIL
                recipient_list=[task.assigned_to.email],
                fail_silently=True,
            )
            return f"Email sent to {task.assigned_to.email}"
    except Task.DoesNotExist:
        return "Task not found"
    return "No assignee or email"
