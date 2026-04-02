from django.db import models

class SensorData(models.Model):
    soil_moisture = models.FloatField()
    temperature = models.FloatField()
    humidity = models.FloatField()
    ph = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)

class Prediction(models.Model):
    risk_level = models.CharField(max_length=10)  # Low, Medium, High
    recommendation = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)