from django.db import models
from django.urls import  reverse
from accounts.models import Account
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.utils import timezone
from datetime import timedelta

# Create your models here.

class Post(models.Model):
    user = models.ForeignKey(Account,on_delete=models.CASCADE)
    content = models.TextField()
    image = models.ImageField(upload_to='posts',null=True,blank=True)
    # video = models.FileField(upload_to='videos',null=True,blank=True,validators=[FileExtensionValidator(allowed_extensions=['mp4'])])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    shared_post = models.ForeignKey('self',on_delete=models.CASCADE,null=True,blank=True,related_name='shares')
    likes = models.ManyToManyField(Account,blank=True,related_name='likes')

    class Meta:
        ordering = ['-created_at','-updated_at']

    @property
    def get_url(self):
        return reverse('post-detail',args=[self.id])


    # def clean(self):
    #     if self.image and self.video:
    #         raise ValidationError("You can upload either an image or a video, not both.")

    def __str__(self):
        return self.content[:50]


class Comment(models.Model):
    user = models.ForeignKey(Account,on_delete=models.CASCADE)
    post = models.ForeignKey(Post,on_delete=models.CASCADE)
    content = models.TextField()
    likes = models.ManyToManyField(Account,blank=True,related_name='comment_likes')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.content[:50]




class Story(models.Model):
    user = models.ForeignKey(Account,on_delete=models.CASCADE)
    image = models.ImageField(upload_to='stories')
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()

    def save(self, *args, **kwargs):
        if not self.expires_at:
            self.expires_at = timezone.now() + timedelta(hours=24)

        super().save(*args, **kwargs)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.user.full_name}\'s Story'