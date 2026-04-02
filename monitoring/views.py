from django.shortcuts import render
from .models import SensorData, Prediction # Siguroha nga na-import ni

def dashboard(request):
    # 1. Kuhaon ang pinaka-ulahing sensor reading
    data = SensorData.objects.last()
    
    # Default values
    risk = "No Data"
    recommendation = "Please add sensor data in the admin panel."

    if data:
        # 2. Ang "Logic" (ML Simulation)
        if data.humidity > 80:
            risk = "High Risk"
            recommendation = "Apply preventive spray"
        elif data.humidity > 60:
            risk = "Medium Risk"
            recommendation = "Monitor closely"
        else:
            risk = "Low Risk"
            recommendation = "All good"

        # 3. I-save ang prediction sa database
        Prediction.objects.create(
            risk_level=risk,
            recommendation=recommendation
        )

    # 4. Kuhaon nato ang history (last 5 predictions) para ipakita sa table
    history = Prediction.objects.all().order_by('-created_at')[:5]

    return render(request, 'monitoring/dashboard.html', {
        'data': data,
        'risk': risk,
        'recommendation': recommendation,
        'history': history  # Ayaw kalimot og pass ani sa HTML
    })