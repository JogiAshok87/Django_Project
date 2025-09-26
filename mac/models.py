from django.db import models
from datetime import datetime
# Create your models here.
from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin


class UserManager(BaseUserManager):
    def create_user(self, email, name, phone, password=None, **extra_fields):
        if not email:
            raise ValueError("Users must have an email")
        email = self.normalize_email(email)
        user = self.model(email=email, name=name, phone=phone, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, name, phone, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        extra_fields.setdefault('is_active', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self.create_user(email, name, phone, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    ROLE_CHOICES = (
        ("Client", "Client"),
        ("Developer", "Developer"),
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    experience = models.IntegerField(null=True, blank=True)   # Only for Developer
    skills = models.TextField(null=True, blank=True)          # Comma separated skills
    password = models.CharField(max_length=128)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = UserManager()

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["name", "phone", "role"]

    def __str__(self):
        return self.email

    # Override groups field with related_name to avoid conflicts
    groups = models.ManyToManyField(
        'auth.Group',
        related_name='mac_user_set',
        blank=True,
        help_text='The groups this user belongs to.',
        verbose_name='groups'
    )

    # Override user_permissions field with related_name to avoid conflicts
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        related_name='mac_user_set',
        blank=True,
        help_text='Specific permissions for this user.',
        verbose_name='user permissions'
    )




class Blog(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to="images/")
    # video = models.FileField(upload_to = "media/")
    description= models.TextField()
    author = models.CharField(max_length=100)
    created_at = models.DateTimeField(default=datetime.now)
    
    def __str__(self):
        return self.title
    

class Contact(models.Model):
    name = models.CharField(max_length=500)
    email = models.EmailField()
    messages = models.TextField()
    image = models.ImageField(upload_to="images/", blank=True, null=True)
    created_at = models.DateTimeField(default=datetime.now)
    is_resolved = models.BooleanField(default=False)
    
    def __str__(self):
        return self.name
    
class ClientInfo(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    status = models.BooleanField(default=False)
    
    def __str__(self):
        return self.name
    
    
