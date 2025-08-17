from django.db import models

# Create your models here.

class Car(models.Model):
    name = models.CharField(max_length=100)
    companyProduced = models.CharField(max_length=100)
    estimatedCost = models.IntegerField()
    batteryArchitecture = models.CharField(max_length=100)
    chargingSpeed = models.CharField(max_length=100)
    range = models.CharField(max_length=100)
    img = models.ImageField(upload_to='pic')
    
    
class Meta:
    app_label = 'automobile'