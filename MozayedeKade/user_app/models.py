from django.contrib.auth.models import User
from django.db import models


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    is_ban = models.BooleanField(default=False)
    ban_until = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        if self.user.first_name:
            return self.user.first_name
        else:
            return self.user.get_full_name()
