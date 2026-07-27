from django.db import models
from accounts.models import Account, FriendRequest
from posts.models import Post, Comment
from groups.models import GroupRequest

# Create your models here.

class Notification(models.Model):
    LIKE = 1
    COMMENT = 2
    FRIEND_REQUEST = 3
    ACCEPT_FRIEND_REQUEST = 4
    SHARE = 5
    GROUP_REQUEST = 6
    ACCEPT_GROUP_REQUEST = 7

    NOTIFICATION_TYPES = [
        (LIKE, "Like"),
        (COMMENT, "Comment"),
        (FRIEND_REQUEST, "Friend Request"),
        (ACCEPT_FRIEND_REQUEST, "Accept Friend Request"),
        (SHARE, "Share"),
        (GROUP_REQUEST,"Group Request"),
        (ACCEPT_GROUP_REQUEST,'Accept Group Request')
    ]

    sender = models.ForeignKey(Account,on_delete=models.CASCADE,related_name='notification_sender')
    receiver = models.ForeignKey(Account,on_delete=models.CASCADE,related_name='notification_receiver')
    post = models.ForeignKey(Post,on_delete=models.SET_NULL,null=True,blank=True)
    comment = models.ForeignKey(Comment,on_delete=models.SET_NULL,null=True,blank=True)
    friend_request = models.ForeignKey(FriendRequest,on_delete=models.SET_NULL,null=True,blank=True)
    group_request = models.ForeignKey(GroupRequest,on_delete=models.SET_NULL,null=True,blank=True)
    notification_type = models.PositiveSmallIntegerField(
        choices=NOTIFICATION_TYPES
    )
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.sender.full_name} - {self.receiver.full_name}\'s Notification'