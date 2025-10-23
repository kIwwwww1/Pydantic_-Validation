from pydantic import BaseModel

class User(BaseModel):
    id: int
    name: str | None = 'User'

# Создание пользователей
user1 = User(id=1)
user2 = User(id=2, name='Danil')

# Проверка типов
print(user1.id, user1.name, user1.model_fields_set)
print(user2.id, user2.name, user2.model_fields_set)

print(user1.model_dump()) # Преобразование модели в словарь Пайтон
print(user1.model_dump_json()) # Преобразование модели в JSON строку

