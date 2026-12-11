from sqlalchemy.orm import Session
import model
import schemas

def create_car(db: Session, car: schemas.CarCreate):
    db_car = model.Car(**car.model_dump())
    db.add(db_car)
    db.commit()
    db.refresh(db_car)
    return db_car

def get_car(db: Session, car_id: int):
    return db.query(model.Car).filter(model.Car.CarID == car_id).first()

def get_cars(db: Session, skip: int = 0, limit: int = 100):
    return db.query(model.Car).offset(skip).limit(limit).all()

def update_car(db: Session, car_id: int, car: schemas.CarBase):
    db_car = db.query(model.Car).filter(model.Car.CarID == car_id).first()
    if db_car:
        for key, value in car.model_dump().items():
            setattr(db_car, key, value)
        db.commit()
        db.refresh(db_car)
    return db_car

def delete_car(db: Session, car_id: int):
    db_car = db.query(model.Car).filter(model.Car.CarID == car_id).first()
    if db_car:
        db.delete(db_car)
        db.commit()
    return db_car

def seed_cars(db: Session):
    sample_cars = [
        model.Car(CarID=1, Make="Toyota", Model="Camry", ManufactureYear=2022, VIN="4T1B11HK5NU123456", FuelType="Hybrid", Mileage=18500, Price=26450.00),
        model.Car(CarID=2, Make="Honda", Model="Civic", ManufactureYear=2023, VIN="2HGFE2F59PH654321", FuelType="Petrol", Mileage=9200, Price=23900.50),
        model.Car(CarID=3, Make="Ford", Model="Mustang", ManufactureYear=2021, VIN="1FA6P8CF8M5112233", FuelType="Petrol", Mileage=31400, Price=34500.00),
        model.Car(CarID=4, Make="Tesla", Model="Model 3", ManufactureYear=2024, VIN="5YJ3E1EA1RF998877", FuelType="Electric", Mileage=1200, Price=38990.00),
        model.Car(CarID=5, Make="Hyundai", Model="Creta", ManufactureYear=2023, VIN="MALPC812LPM445566", FuelType="Diesel", Mileage=15600, Price=18500.75),
        model.Car(CarID=6, Make="BMW", Model="3 Series", ManufactureYear=2020, VIN="WBA5R1C52LA778899", FuelType="Petrol", Mileage=42000, Price=31200.00),
        model.Car(CarID=7, Make="Mahindra", Model="XUV700", ManufactureYear=2024, VIN="MA1YU2HH2R6334455", FuelType="Diesel", Mileage=0, Price=24800.00),
        model.Car(CarID=8, Make="Tata", Model="Nexon EV", ManufactureYear=2023, VIN="MAT627165PKE88990", FuelType="Electric", Mileage=11300, Price=19250.00),
        model.Car(CarID=9, Make="Maruti Suzuki", Model="Swift", ManufactureYear=2022, VIN="MBHCZC63SNN556677", FuelType="CNG", Mileage=24100, Price=9800.00),
        model.Car(CarID=10, Make="Kia", Model="Seltos", ManufactureYear=2024, VIN="MZBFE811LRN223344", FuelType="Petrol", Mileage=500, Price=21499.99),
    ]
    db.add_all(sample_cars)
    db.commit()
    return {"message": "10 cars inserted successfully"}
