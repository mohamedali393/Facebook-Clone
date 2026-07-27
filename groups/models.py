from django.db import models
from accounts.models import Account
from django.urls import reverse

# Create your models here.


class Group(models.Model):
    owner = models.ForeignKey(Account,on_delete=models.CASCADE,related_name='owned_groups')
    name = models.CharField(max_length=100,unique=True)
    image = models.ImageField(default='groups/defaul.jpg',upload_to='groups')
    description = models.TextField()
    members = models.ManyToManyField(
        Account,
        related_name='groups_members',
        blank=True
    )
    is_private = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    @property
    def get_url(self):
        return reverse('group',args=[self.pk])

    def has_sent_request(self,user):
        return GroupRequest.objects.filter(group=self,user=user).exists()

    def __str__(self):
        return self.name



class GroupPost(models.Model):
    group = models.ForeignKey(Group,on_delete=models.CASCADE)
    user = models.ForeignKey(Account,on_delete=models.CASCADE)
    content = models.TextField()
    image = models.ImageField(null=True,blank=True,upload_to='group-posts')
    likes = models.ManyToManyField(Account,blank=True,related_name='group_post_likes')
    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def get_url(self):
        return reverse('group-post-detail',args=[self.pk])

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.content[:50]



class GroupRequest(models.Model):
    user = models.ForeignKey(Account,on_delete=models.CASCADE)
    group = models.ForeignKey(Group,on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = [['user','group']]
        ordering = ['-created_at']


    def __str__(self):
        return f'{self.user.full_name} - {self.group.name}'




class CommentGroup(models.Model):
    post = models.ForeignKey(GroupPost,on_delete=models.CASCADE)
    user = models.ForeignKey(Account,on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.content[:50]