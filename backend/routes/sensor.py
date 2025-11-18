from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import SessionLocal, engine
from ..models import Base, SensorData
from ..schemas import SensorDataCreate, SensorDataResponse

router = APIRouter(prefix="/sensor", tags=["Sensor Data"])


# create tables
Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/add", response_model=SensorDataResponse)
def add_sensor_data(data: SensorDataCreate, db: Session = Depends(get_db)):
    new_entry = SensorData(
        voltage=data.voltage,
        current=data.current,
        power=data.power
    )
    db.add(new_entry)
    db.commit()
    db.refresh(new_entry)
    return new_entry

@router.get("/history")
def get_history(db: Session = Depends(get_db)):
    return db.query(SensorData).all()
