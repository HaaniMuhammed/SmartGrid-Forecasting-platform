from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.database import get_db
from backend import models
import numpy as np

router = APIRouter(
    prefix="/forecast",
    tags=["Forecast"]
)

# ---- Simple baseline model (Moving Average) ----
def moving_average_forecast(values, window=3, steps=10):
    """Predict next N steps using last 'window' average."""
    predictions = []
    for i in range(steps):
        avg = np.mean(values[-window:])
        predictions.append(avg)
        values = np.append(values, avg)
    return predictions


@router.get("/")
def generate_forecast(db: Session = Depends(get_db)):
    # Fetch last 50 entries (or fewer)
    rows = db.query(models.SensorData)\
             .order_by(models.SensorData.timestamp.desc())\
             .limit(50).all()

    if not rows:
        return {"error": "No data available"}

    # Reverse into chronological order
    rows = rows[::-1]

    power_values = [row.power for row in rows]

    # Forecast next 12 future points
    forecast = moving_average_forecast(power_values, window=5, steps=12)

    return {
        "status": "success",
        "past_values": power_values,
        "forecast_values": forecast
    }
