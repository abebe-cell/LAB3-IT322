from django.contrib import admin
from .models import SensorData, Prediction

admin.site.register(SensorData)
admin.site.register(Prediction)