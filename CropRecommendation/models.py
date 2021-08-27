from django.db import models
class Cropdata(models.Model):
    crop_name = models.CharField(null=False,max_length=225)
    groundwater = models.CharField(null=False,max_length=225)
    rainfall = models.CharField(null=False,max_length=225)
    
    def __str__(self):
        return self.crop_name