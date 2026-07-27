from django.db import models
from accounts.models import Account
from django.urls import reverse

# Create your models here.


class MarketplaceItem(models.Model):
    CONDITION_CHOICES = [
        ('new', 'New'),
        ('like_new', 'Like New'),
        ('good', 'Good'),
        ('fair', 'Fair'),
        ('poor', 'Poor'),
    ]

    CATEGORY_CHOICES = [
        ('electronics', 'Electronics'),
        ('vehicles', 'Vehicles'),
        ('fashion', 'Fashion'),
        ('home', 'Home & Garden'),
        ('sports', 'Sports'),
        ('books', 'Books'),
        ('toys', 'Toys'),
        ('other', 'Other'),
    ]

    seller = models.ForeignKey(Account,on_delete=models.CASCADE,related_name='marketplace_items')
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    category = models.CharField(max_length=100,choices=CATEGORY_CHOICES)
    condition = models.CharField(
        max_length=20,
        choices=CONDITION_CHOICES
    )
    location = models.CharField(max_length=100)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    @property
    def get_url(self):
        return reverse('marketplace',args=[self.id])

    def __str__(self):
        return self.title



class MarketplaceImage(models.Model):
    item = models.ForeignKey(
        MarketplaceItem,
        on_delete=models.CASCADE,
        related_name='images'
    )
    image = models.ImageField(upload_to='marketplace')
    created_at = models.DateTimeField(auto_now_add=True)