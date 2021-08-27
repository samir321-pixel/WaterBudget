from django.db import models

class Taluka(models.Model):
    taluka_name = models.CharField(primary_key=True,max_length=100,null=False)
    def __str__(self):
        return self.taluka_name
class Village(models.Model):
    taluka_name = models.ForeignKey(Taluka,on_delete=models.CASCADE,blank=True)
    village_name = models.CharField(primary_key=False,max_length=150,null=False)
    population= models.BigIntegerField()
    def __str__(self):
        return self.village_name
    
