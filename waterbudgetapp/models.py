from django.db import models
from waterbudgetadmin.models import Taluka, Village

class Rainfall(models.Model):
    taluka_name= models.ForeignKey(Taluka,on_delete=models.CASCADE)
    village_id=models.ForeignKey(Village,on_delete=models.CASCADE,blank=True,null=False)
    year = models.IntegerField(null=False)
    January = models.FloatField(null=False,default=0.0)
    February = models.FloatField(null=False,default=0.0)
    March = models.FloatField(null=False,default=0.0)
    April= models.FloatField(null=False,default=0.0)
    May = models.FloatField(null=False,default=0.0)
    June = models.FloatField(null=False,default=0.0)
    July = models.FloatField(null=False,default=0.0)
    August = models.FloatField(null=False,default=0.0)
    September = models.FloatField(null=False,default=0.0)
    October = models.FloatField(null=False,default=0.0)
    November = models.FloatField(null=False,default=0.0)
    December = models.FloatField(null=False,default=0.0)
    def __str__(self):
        return str(self.village_id)
        
class Temperature(models.Model):
    taluka_name = models.ForeignKey(Taluka,on_delete=models.CASCADE)
    village_id=models.ForeignKey(Village,on_delete=models.CASCADE,blank=True,null=False)
    year = models.IntegerField(null=False)
    January = models.FloatField(null=False,default=0.0)
    February = models.FloatField(null=False,default=0.0)
    March = models.FloatField(null=False,default=0.0)
    April= models.FloatField(null=False,default=0.0)
    May = models.FloatField(null=False,default=0.0)
    June = models.FloatField(null=False,default=0.0)
    July = models.FloatField(null=False,default=0.0)
    August = models.FloatField(null=False,default=0.0)
    September = models.FloatField(null=False,default=0.0)
    October = models.FloatField(null=False,default=0.0)
    November = models.FloatField(null=False,default=0.0)
    December = models.FloatField(null=False,default=0.0)
    def __str__(self):
        return  str(self.village_id)
