from pydantic import BaseModel
from typing import Optional
from decimal import Decimal

class CarBase(BaseModel):
    Make: str
    Model: str
    ManufactureYear: int
    VIN: Optional[str] = None
    FuelType: Optional[str] = None
    Mileage: Optional[int] = 0
    Price: Optional[Decimal] = None

class CarCreate(CarBase):
    CarID: Optional[int] = None

class CarResponse(CarBase):
    CarID: int

    class Config:
        from_attributes = True
