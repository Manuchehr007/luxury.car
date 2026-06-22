from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, crud
from database import engine, get_db

app = FastAPI()

models.Base.metadata.create_all(bind=engine)

# Пользователи
@app.post("/users/")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    return crud.create_user(db, user)

@app.get("/users/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = crud.get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    crud.delete_user(db, user_id)
    return {"message": "User deleted"}

# Автомобили
@app.post("/cars/")
def create_car(car: schemas.CarCreate, db: Session = Depends(get_db)):
    return crud.create_car(db, car)

@app.get("/cars/")
def list_cars(db: Session = Depends(get_db)):
    return crud.get_cars(db)

@app.delete("/cars/{car_id}")
def delete_car(car_id: int, db: Session = Depends(get_db)):
    crud.delete_car(db, car_id)
    return {"message": "Car deleted"}

# Бронирование
@app.post("/rentals/")
def create_rental(rental: schemas.Booking, db: Session = Depends(get_db)):
    new_rental = crud.create_rental(db, rental)
    if not new_rental:
        raise HTTPException(status_code=400, detail="Car is not available")
    return new_rental
