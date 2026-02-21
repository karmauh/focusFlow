from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from tasks.models import Project, Task
from .models import AuditLog

@receiver(post_save, sender=Task)
@receiver(post_save, sender=Project)
def log_save(sender, instance, created, **kwargs):
    action = 'CREATE' if created else 'UPDATE'
    # How to get user? Signals don't have request. 
    # Usually we need middleware to set thread-local user, or pass it implicitly.
    # For now, we'll log what we can. 
    # If updated, we might want to check changed fields.
    
    # Needs middleware to get current user if not passed context.
    # We will implement a simplified log here or assume user is set on instance if passed.
    # But standard signals dont have user.
    # We'll skip user for now or fix with middleware later.
    
    details = f"Instance {instance} saved."
    AuditLog.objects.create(
        user=None, # ToDo: Thread local or other mechanism
        action=action,
        model_name=sender.__name__,
        object_id=str(instance.pk),
        details=details
    )

@receiver(post_delete, sender=Task)
def log_delete(sender, instance, **kwargs):
    AuditLog.objects.create(
        user=None,
        action='DELETE',
        model_name=sender.__name__,
        object_id=str(instance.pk),
        details=f"Instance {instance} deleted."
    )
