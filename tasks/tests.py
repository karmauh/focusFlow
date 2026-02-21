from django.test import TestCase, Client
from django.contrib.auth import get_user_model
from tasks.models import Project, Task

User = get_user_model()

class TaskManagerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser', password='password')
        self.client = Client()
        self.client.login(username='testuser', password='password')
        self.project = Project.objects.create(title='Test Project', owner=self.user)

    def test_dashboard_access(self):
        response = self.client.get('/dashboard/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Project')

    def test_task_creation_and_list(self):
        task = Task.objects.create(
            title='Test Task', 
            project=self.project, 
            assigned_to=self.user,
            priority=1
        )
        response = self.client.get('/tasks/?status=TODO')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Task')
        
    def test_heuristics_integration(self):
        # Heuristics require deadline to bump priority
        from django.utils import timezone
        from datetime import timedelta
        
        deadline = timezone.now() + timedelta(hours=2)
        task = Task.objects.create(
            title='Urgent Task', 
            project=self.project, 
            assigned_to=self.user,
            priority=1, # Default
            deadline=deadline
        )
        # Check if priority bumped (logic says < 1 day adds +3 to score=1 -> 4)
        # Wait, my logic was: score starts at 1. if < 1 day, score +=3 -> 4.
        # min(4, 5) -> 4.
        self.assertEqual(task.priority, 4)
