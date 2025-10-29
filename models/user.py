from pydantic import BaseModel, EmailStr

class User(BaseModel):
    name: str
    email: EmailStr  # автоматическая валидация email
    membership_id: str