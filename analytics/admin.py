from django.contrib import admin
from .models import AuditLog, ProductivityMetric

admin.site.register(AuditLog)
admin.site.register(ProductivityMetric)
