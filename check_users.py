import os
import sys
import django

# Add the project directory to the Python path
sys.path.append('c:/Users/HI/work/FirstProject/apple')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'apple.settings')

# Setup Django
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

try:
    users = User.objects.all()
    if users:
        print("Existing users in the database:")
        for user in users:
            print(f"Username: {user.username}")
            print(f"Email: {user.email}")
            print(f"Is superuser: {user.is_superuser}")
            print("---")
    else:
        print("No users found in the database.")
except Exception as e:
    print(f"Error: {e}")
