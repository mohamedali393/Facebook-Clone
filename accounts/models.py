from django.db import models
from django.urls import reverse
from django.core.exceptions import ValidationError
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin

# Create your models here.

class AccountManager(BaseUserManager):
    def create_user(self,first_name,last_name,username,email,password=None):
        if not first_name:
            raise ValueError('A user must have first_name')

        if not last_name:
            raise ValueError('A user must have last_name')

        if not username:
            raise ValueError('A user must have username')

        if not email:
            raise ValueError('A user must have email')

        if not password:
            raise ValueError('A user must have password')
        
        user = self.model(
            first_name=first_name,
            last_name=last_name,
            username=username,
            email=self.normalize_email(email)
        )

        user.set_password(password)
        user.save(using=self._db)

        return user


    def create_superuser(self,first_name,last_name,username,email,password):
        user = self.create_user(
            first_name=first_name,
            last_name=last_name,
            username=username,
            email=email,
            password=password
        )

        user.is_admin = True
        user.is_staff = True
        user.is_superuser = True

        user.save(using=self._db)

        return user

class Account(AbstractBaseUser,PermissionsMixin):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    username = models.CharField(max_length=100,unique=True)
    email = models.EmailField(max_length=255,unique=True)
    password = models.CharField(max_length=60)
    created_at = models.DateTimeField(auto_now_add=True)
    is_admin = models.BooleanField(default=False)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    friends = models.ManyToManyField('self',blank=True,symmetrical=True)

    objects = AccountManager()
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name','last_name','username']

    @property
    def full_name(self):
        return f'{self.first_name} {self.last_name}'

    def __str__(self):
        return self.full_name



class Profile(models.Model):
    user = models.OneToOneField(Account,on_delete=models.CASCADE)
    photo = models.ImageField(upload_to='profiles',default='profiles/user-default.png')
    image_cover = models.ImageField(upload_to='cover-images',default='cover-images/default.jpg')
    intro = models.CharField(max_length=255,blank=True)
    work = models.CharField(max_length=100,blank=True)
    university = models.CharField(max_length=100,blank=True)
    study = models.CharField(max_length=100,blank=True)
    location = models.CharField(max_length=100,blank=True)
    city = models.CharField(max_length=100,blank=True)
    country = models.CharField(max_length=100,blank=True)
    birth_date = models.DateField(null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def get_url(self):
        return reverse('profile',args=[self.id])


    def __str__(self):
        return self.user.full_name




class FriendRequest(models.Model):
    sender = models.ForeignKey(Account,on_delete=models.CASCADE,related_name='friend_sender')
    receiver = models.ForeignKey(Account,on_delete=models.CASCADE,related_name='friend_receiver')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        unique_together = [['sender','receiver']]

    def clean(self):
        if self.sender == self.receiver:
            raise ValidationError("You can't send a friend request to yourself.")

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f'{self.sender.full_name} - {self.receiver.full_name}'


class Photo(models.Model):
    user = models.ForeignKey(Account,on_delete=models.CASCADE)
    image = models.ImageField(upload_to='images')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'Photo {self.created_at}'