from typing import List
from pydantic import BaseModel, Field, EmailStr
from decimal import Decimal

class User(BaseModel):
    name: str = Field(default='Danil')

user1 = User(name='Kirill')
user2 = User()
print(user1.name)
print(user2.name)

class UserProfile(BaseModel):
    username: str = Field(min_length=3, max_length=15)
    email: EmailStr = Field(...)
    age: int = Field(gt=10, le=120)
    height: float = Field(gt=0.0)
    is_activ: bool = Field(default=True)
    balance: Decimal = Field(max_digits=10, decimal_places=2)
    favorite_numbers: List[int] = Field(min_length=1)

user3 = UserProfile(username='Danil',
                    email='test1main@gmail.com',
                    age=18,
                    height= 12.2,
                    is_activ=True,
                    balance=9999.99,
                    favorite_numbers=[2,5]
                    )

print(user3.model_dump())