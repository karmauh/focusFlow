from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'api/projects', views.ProjectViewSet, basename='project')
router.register(r'api/tasks', views.TaskViewSet, basename='task')
router.register(r'api/tags', views.TagViewSet, basename='tag')

urlpatterns = [
    path('', views.dashboard, name='home'),
    path('api/', include(router.urls)),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('tasks/', views.task_list, name='task-list'),
    path('projects/new/', views.create_project, name='create-project'),
    path('projects/<int:pk>/archive/', views.archive_project, name='archive-project'),
    path('tasks/new/', views.create_task, name='create-task'),
    path('tasks/<int:pk>/edit/', views.edit_task, name='edit-task'),
]
