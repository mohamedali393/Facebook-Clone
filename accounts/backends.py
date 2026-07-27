from django.contrib.auth.backends import ModelBackend
from .models import Account


class EmailOrUsernameBackend(ModelBackend):

    def authenticate(self, request, username=None, password=None, **kwargs):

        if username is None or password is None:
            return None

        try:
            if '@' in username:
                user = Account.objects.get(email=username)
            else:
                user = Account.objects.get(username=username)

        except Account.DoesNotExist:
            return None

        if user.check_password(password):
            return user

        return None