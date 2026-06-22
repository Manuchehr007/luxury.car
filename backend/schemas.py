from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# Схемы для пользователей
class UserBase(BaseModel):
    email: str
    full_name: str

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Схемы для автомобилей
class CarBase(BaseModel):
    brand: str
    model: str
    year: int
    price_per_day: float

class CarCreate(CarBase):
    pass

class Car(CarBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

# Схемы для бронирования
class BookingBase(BaseModel):
    user_id: int
    car_id: int
    days: int
    start_date: datetime
    end_date: datetime

class BookingCreate(BookingBase):
    pass

class Booking(BookingBase):
    id: int
    created_at: datetime
    total_price: float

    class Config:
        from_attributes = True
