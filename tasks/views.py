from django.shortcuts import render, get_object_or_404, redirect
from rest_framework import viewsets, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Project, Task, Tag
from .serializers import ProjectSerializer, TaskSerializer, TagSerializer
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .forms import ProjectForm, TaskForm
from django.http import HttpResponse

# API Views
class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Project.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        # Filter tasks by project owner or assigned to user
        return Task.objects.filter(project__owner=self.request.user) | Task.objects.filter(assigned_to=self.request.user)

class TagViewSet(viewsets.ModelViewSet):
    serializer_class = TagSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = Tag.objects.all()

# HTMX Views
# @login_required  <-- Removed to allow landing page
def dashboard(request):
    if not request.user.is_authenticated:
        return render(request, 'landing.html')
        
    projects = Project.objects.filter(owner=request.user, is_archived=False)
    tasks = Task.objects.filter(assigned_to=request.user).order_by('deadline')
    context = {
        'projects': projects,
        'tasks': tasks,
    }
    return render(request, 'tasks/dashboard.html', context)

@login_required
def create_project(request):
    if request.method == 'POST':
        form = ProjectForm(request.POST)
        if form.is_valid():
            project = form.save(commit=False)
            project.owner = request.user
            project.save()
            # If HTMX, return a partial for the project list item or a redirect/refresh trigger
            if request.htmx:
                response = HttpResponse()
                response['HX-Trigger'] = 'projectListChanged'
                return response
            return redirect('dashboard')
    else:
        form = ProjectForm()
    
    context = {'form': form, 'title': 'Create New Project'}
    if request.htmx:
        return render(request, 'tasks/partials/project_form.html', context)
    return render(request, 'tasks/project_form.html', context)

@login_required
def archive_project(request, pk):
    project = get_object_or_404(Project, pk=pk, owner=request.user)
    project.is_archived = True
    project.save()
    if request.htmx:
        response = HttpResponse()
        response['HX-Trigger'] = 'projectListChanged'
        return response
    return redirect('dashboard')

@login_required
def create_task(request):
    if request.method == 'POST':
        form = TaskForm(request.user, request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            if not task.assigned_to:
                 task.assigned_to = request.user
            task.save()
            if request.htmx:
                response = HttpResponse()
                response['HX-Trigger'] = 'taskListChanged'
                return response
            return redirect('dashboard')
    else:
        form = TaskForm(request.user)
    
    context = {'form': form, 'title': 'Create New Task'}
    if request.htmx:
        return render(request, 'tasks/partials/task_form.html', context)
    return render(request, 'tasks/task_form.html', context)

@login_required
def edit_task(request, pk):
    task = get_object_or_404(Task, pk=pk, assigned_to=request.user)
    if request.method == 'POST':
        form = TaskForm(request.user, request.POST, instance=task)
        if form.is_valid():
            form.save()
            if request.htmx:
                response = HttpResponse()
                response['HX-Trigger'] = 'taskListChanged'
                return response
            return redirect('dashboard')
    else:
        form = TaskForm(request.user, instance=task)
    
    context = {'form': form, 'title': 'Edit Task', 'task': task}
    if request.htmx:
        return render(request, 'tasks/partials/task_form.html', context)
    return render(request, 'tasks/task_form.html', context)

@login_required
def task_list(request):
    filter_status = request.GET.get('status')
    tasks = Task.objects.filter(assigned_to=request.user)
    if filter_status:
        tasks = tasks.filter(status=filter_status)
    context = {'tasks': tasks}
    if request.htmx:
        return render(request, 'tasks/partials/task_list.html', context)
    return render(request, 'tasks/task_list_full.html', context)
