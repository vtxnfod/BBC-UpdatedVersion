from django.contrib.auth.models import PermissionsMixin, UserManager
from django.contrib.auth.base_user import AbstractBaseUser
from django.db import models
import datetime

class CustomUserManager(UserManager):
    def _create_user(self, phone, password, **extra_field):
        user = self.model(
            phone=phone,
            password=password,
            **extra_field
        )
        user.set_password(str(password))
        user.save()
        return user

    def create_user(self, **extra_fields):
        extra_fields['is_staff'] = False
        extra_fields['is_superuser'] = False
        return self._create_user(**extra_fields)
    
    def create_superuser(self, **extra_fields):
            extra_fields['is_staff'] = True
            extra_fields['is_superuser'] = True
            return self._create_user(**extra_fields)

class User(AbstractBaseUser, PermissionsMixin):
    phone = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=128)
    age = models.SmallIntegerField(default=18)

    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)

    USERNAME_FIELD = 'phone'
    REQUIRED_FIELDS = ['name', 'age']
    
    objects = CustomUserManager() 
    
class Otp(models.Model):
    key = models.CharField(max_length=100, unique=True)
    mobile = models.CharField(max_length=20)
    
    
    tries = models.SmallIntegerField(default=0)
    is_expired = models.BooleanField(default=False)
    is_confirmed = models.BooleanField(default=False)
    

    extra = models.JSONField(default=dict)
    by = models.CharField(max_length=10, default='login', choices=[
        ('login', "Login"),
        ('regis', "Registration")
    ])
    
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    
    def save(self, *args, **kwargs):
        if self.tries >= 3:
            self.is_expired = True
        if self.is_confirmed:
            self.is_expired = True
        return super(Otp, self).save(*args, **kwargs)
    
    def make_expire(self, conf=False):
        self.is_expired = True
        self.is_confirmed = conf
        self.save()
        
    def add_tries(self):
        self.tries += 1
        self.save()
        
    def check_time(self, minut=3):
        created = self.created
        now = datetime.datetime.now(created.tzinfo)
        farq = (now - created).total_seconds()
        
        if farq > minut * 60:
            self.make_expire()
            return False
        return True