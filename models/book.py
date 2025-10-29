from typing import List
from pydantic import BaseModel, validator

class Book(BaseModel):
    title: str
    author: str
    year: int
    available: bool = True
    categories: List[str]

    @validator('year')
    def year_must_be_reasonable(cls, v):
        if v < 0 or v > 2025:
            raise ValueError('Год должен быть в разумных пределах')
        return v

    @validator('categories')
    def categories_must_not_be_empty(cls, v):
        if not v:
            raise ValueError('Книга должна иметь хотя бы одну категорию')
        return v