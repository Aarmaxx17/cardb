from sqlalchemy import Column, Integer, String, DECIMAL
from database import Base

class Car(Base):
    __tablename__ = "Cars"

    CarID = Column(Integer, primary_key=True, index=True, autoincrement=True)
    Make = Column(String(50), nullable=False)
    Model = Column(String(50), nullable=False)
    ManufactureYear = Column(Integer, nullable=False)
    VIN = Column(String(17), unique=True)
    FuelType = Column(String(20))
    Mileage = Column(Integer, default=0)
    Price = Column(DECIMAL(10, 2))
