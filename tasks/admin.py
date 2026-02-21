from django.contrib import admin
from .models import Project, Task, SubTask, Tag

class SubTaskInline(admin.TabularInline):
    model = SubTask
    extra = 1

class TaskAdmin(admin.ModelAdmin):
    list_display = ('title', 'project', 'status', 'priority', 'deadline', 'assigned_to')
    list_filter = ('status', 'priority', 'project')
    search_fields = ('title', 'description')
    inlines = [SubTaskInline]

admin.site.register(Project)
admin.site.register(Task, TaskAdmin)
admin.site.register(Tag)
