from typing import Optional, List
from pydantic import BaseModel

class Food(BaseModel):
    name: str
    price: float
    ingredients: Optional[List[str]] = None


class Restoran(BaseModel):
    name: str
    location: str
    foods: list[Food]

restoran = Restoran(name='Вкусно и точка', location='Москва', foods=[
    Food(name='Спаггети', price=1250.0, ingredients=['Томаты', 'Паста']),
    Food(name='Кофе', price=120.0)
    ])

print(restoran.model_dump()['location'])