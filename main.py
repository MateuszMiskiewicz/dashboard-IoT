DATABASE_URL = "postgresql://postgres:1234@localhost:5432/iot"

import fastapi
from pydantic import BaseModel
from database import SessionLocal, engine, Base
from models import Sensor
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime
app = fastapi.FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

class SensorData(BaseModel):
    name: str
    temperature: float
    humidity: float

@app.post("/sensor")
def post_sensor(sensor_data: SensorData):
    db = SessionLocal()
    new_sensor = Sensor(
        name=sensor_data.name,
        temperature=sensor_data.temperature,
        humidity=sensor_data.humidity
    )
    db.add(new_sensor)
    db.commit()
    db.refresh(new_sensor)
    db.close()
    return new_sensor

@app.get("/items")
def get_items(
    min_temp: float = None,
    max_temp: float = None,
    from_date: str = None
):
    db = SessionLocal()
    query = db.query(Sensor)

    if min_temp is not None:
        query = query.filter(Sensor.temperature >= min_temp)

    if max_temp is not None:
        query = query.filter(Sensor.temperature <= max_temp)

    if from_date is not None:
        dt = datetime.fromisoformat(from_date)
        query = query.filter(Sensor.timestamp >= dt)

    result = query.all()
    db.close()
    return result



