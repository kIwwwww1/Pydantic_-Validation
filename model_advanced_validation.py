from turtle import position
from pydantic import BaseModel, EmailStr, Field, conlist, PositiveInt, HttpUrl

url_website = 'https://www.youtube.com/'

class BaseData(BaseModel):
    name: str
    email: EmailStr

class Address(BaseModel):
    street: str
    city: str

class Owner(BaseData):
    pass

class Employee(BaseData):
    position: str

class Restoran(BaseModel):
    name: str
    address: Address
    owner: Owner
    employees: conlist(Employee, min_length=2)
    number_of_seatse: PositiveInt
    website: HttpUrl

address = Address(street='у Пушкина', city='Москва')
owner = Owner(name='Danil', email='test1main@gmail.com')
employees = [
    {'name': 'Vika', 'email': 'test2main@gmail.com', 'position': 'Повар'},
    {'name': 'Kirill', 'email': 'test3main@mail.ru', 'position': 'Шеф'}
]

restoran = Restoran(name='Вкусно и Точка', address=address, owner=owner, 
                    employees=employees, number_of_seatse=50, website=url_website)

respons = restoran.model_dump()
for key, value in respons.items():
    print(f'{key} === {value}')