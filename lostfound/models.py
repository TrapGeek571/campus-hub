from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class LostItem(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=200)
    date_lost = models.DateField()
    image = models.ImageField(upload_to='lostfound/', blank=True, null=True)
    posted_by = models.ForeignKey(User, on_delete=models.CASCADE)
    is_found = models.BooleanField(default=False)
    found_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='found_items')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class FoundItem(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    location = models.CharField(max_length=200)
    date_found = models.DateField()
    image = models.ImageField(upload_to='lostfound/', blank=True, null=True)
    posted_by = models.ForeignKey(User, on_delete=models.CASCADE)
    is_returned = models.BooleanField(default=False)
    returned_to = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='returned_items')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

