from typing import Any
from pydantic import BaseModel, EmailStr, field_validator, model_validator

class User(BaseModel):
    name: str
    email: EmailStr

    @field_validator('name')
    @classmethod
    def name_validator(cls, user_name: str):
        if ' ' not in user_name:
            raise ValueError('В имени должен быть " "')
        return user_name.capitalize()

try:
    user1 = User(name='иван в', email='test1main@gmail.com')
except Exception as e:
    print(e)

class Owner(BaseModel):
    name: str
    email: EmailStr

    @model_validator(mode='before')
    @classmethod
    def validate_class_owner(cls, data: Any):
        if isinstance(data, dict):
            if 'password' in data:
                raise ValueError('Не должно быть поля password')
            if 'card_number' in data:
                raise ValueError('Не должно быть поля card_number')
        return data
    
    @model_validator(mode='after')
    def validate_data(self):
        if ' ' not in self.name:
            raise ValueError('В имени должен быть " "')
        return self
try:
    Owner(name='Danil k', email='daniltest@email.com')
except Exception as e:
    print(e)



        
