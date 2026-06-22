from sqlalchemy.orm import Session
import models, schemas
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Пользователи
def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = pwd_context.hash(user.password)
    db_user = models.User(username=user.email, hashed_password=hashed_password)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def delete_user(db: Session, user_id: int):
    db.query(models.User).filter(models.User.id == user_id).delete()
    db.commit()

# Автомобили
def create_car(db: Session, car: schemas.CarCreate):
    db_car = models.Car(**car.dict())
    db.add(db_car)
    db.commit()
    db.refresh(db_car)
    return db_car

def get_cars(db: Session):
    return db.query(models.Car).all()

def delete_car(db: Session, car_id: int):
    db.query(models.Car).filter(models.Car.id == car_id).delete()
    db.commit()

# Бронирование
def create_rental(db: Session, rental: schemas.Booking):
    car = db.query(models.Car).filter(models.Car.id == rental.car_id).first()
    if not car or not car.is_available:
        return None
    total_price = car.price_per_day * rental.days
    db_rental = models.Rental(user_id=rental.user_id, car_id=rental.car_id, days=rental.days, total_price=total_price)
    car.is_available = False
    db.add(db_rental)
    db.commit()
    db.refresh(db_rental)
    return db_rental
