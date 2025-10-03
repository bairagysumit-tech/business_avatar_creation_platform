

# Create your models here.
from django.db import models
from django.contrib.auth.models import User



# Create your models here.

class AllData(models.Model):
    name = models.CharField(max_length = 10)
    
    
class UserData(models.Model):
    user        = models.OneToOneField(User, on_delete=models.CASCADE)
    name        = models.TextField(null=True, blank = True)
    product_in  = models.TextField(null=True, blank = True)
    url         = models.TextField(null=True, blank = True)
    niche       = models.TextField(null=True, blank = True)
    solutions   = models.TextField(null=True, blank = True)
    value       = models.TextField(null=True, blank = True)
    different   = models.TextField(null=True, blank = True)
    avatar_in   = models.TextField(null=True, blank = True)
    avatar      = models.TextField(null=True, blank = True)
    narrative   = models.TextField(null=True, blank = True)
    proposition = models.TextField(null=True, blank = True)
    brandvoice  = models.TextField(null=True, blank = True)
    product     = models.TextField(null=True, blank = True)
    tree        = models.TextField(null=True, blank = True)
    social      = models.TextField(null=True, blank = True)
    ext0        = models.TextField(null=True, blank = True)
    ext1        = models.TextField(null=True, blank = True)
    def __str__(self):
        return self.user