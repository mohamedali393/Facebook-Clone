from django.contrib import admin
from .models import Account, Profile, FriendRequest

# Register your models here.

class AccountAdmin(admin.ModelAdmin):
    list_display = ('first_name','last_name','username','email')
    list_display_links = ('first_name','last_name')
    readonly_fields = ('password','last_login','created_at')

admin.site.register(Account,AccountAdmin)
admin.site.register(Profile)
admin.site.register(FriendRequest)