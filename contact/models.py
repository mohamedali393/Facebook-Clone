from django.db import models
from accounts.models import Account
from marketplace.models import MarketplaceItem

# Create your models here.

class Thread(models.Model):
    sender = models.ForeignKey(Account,on_delete=models.CASCADE,related_name='thread_sender')
    receiver = models.ForeignKey(Account,on_delete=models.CASCADE,related_name='thread_receiver')
    marketplace = models.ForeignKey(
        MarketplaceItem,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = [['sender','receiver']]
        ordering = ['-created_at']

    def __str__(self):
        return f'Thread {self.sender.full_name} - {self.receiver.full_name}'



class Message(models.Model):
    thread = models.ForeignKey(Thread,on_delete=models.CASCADE)
    sender = models.ForeignKey(Account,on_delete=models.CASCADE,related_name='sender')
    receiver = models.ForeignKey(Account,on_delete=models.CASCADE,related_name='receiver')
    content = models.TextField()
    image = models.ImageField(upload_to='messages',null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return self.content[:50]