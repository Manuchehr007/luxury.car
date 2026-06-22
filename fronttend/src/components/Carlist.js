import React, { useEffect, useState } from "react";
import axios from "axios";

function CarList() {
    const [cars, setCars] = useState([]);

    useEffect(() => {
        axios.get("http://localhost:8000/cars/")
            .then(response => setCars(response.data))
            .catch(error => console.error("Ошибка при получении машин", error));
    }, []);

    return (
        <div>
            <h1>Автомобили</h1>
            <ul>
                {cars.map(car => (
                    <li key={car.id}>
                        {car.brand} {car.model} - ${car.price_per_day}/день
                        {car.is_available ? <button>Забронировать</button> : <span>Занято</span>}
                    </li>
                ))}
            </ul>
        </div>
    );
}

export default CarList;
