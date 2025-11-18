from fastapi import FastAPI
from backend.routes import sensor
from backend.routes import forecast
from fastapi.middleware.cors import CORSMiddleware



app = FastAPI(
    title="SmartGrid Energy Platform",
    description="API for collecting energy data, storing it, and running predictions",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # allow frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(sensor.router)

@app.get("/")
def home():
    return {"message": "SmartGrid Backend Running"}

app.include_router(forecast.router)