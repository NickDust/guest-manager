from django.db import models

class GuestModel(models.Model):
    
    first_name = models.CharField(max_length=80)
    last_name = models.CharField(max_length=80)
    email = models.EmailField(max_length=254, unique=True)
    phone = models.CharField(max_length=11)
    special_request = models.TextField(blank=True, null=True)
    is_regular = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.last_name} {self.first_name}"
    
class GuestReviewModel(models.Model):

    guest = models.ForeignKey(GuestModel, on_delete=models.CASCADE)
    thumb = models.BooleanField()
    description = models.TextField(blank=True)
    timestamp = models.DateTimeField(auto_now_add=True)

