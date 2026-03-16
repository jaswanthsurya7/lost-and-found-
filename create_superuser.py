import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from django.contrib.auth.models import User

if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@example.com', 'admin123')
    print("Superuser created successfully! Username: admin, Password: admin123")
else:
    print("Superuser 'admin' already exists. Password is likely admin123, or whatever you set it to.")
